from rest_framework import viewsets, status, permissions, views
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta
from django.db.models import Q
from .models import EmergencyAlert, UserLocation
from .serializers import EmergencyAlertSerializer, UserLocationSerializer, UserShortSerializer
from .services import SOSDispatchService
from .constants import STATUS_PENDING, STATUS_ACCEPTED, STATUS_ON_THE_WAY, STATUS_RESOLVED, STATUS_CANCELLED
from common.utils import calculate_haversine_distance

User = get_user_model()

class EmergencyAlertViewSet(viewsets.ModelViewSet):
    """
    Handles SOS alert creation, assignment, and status updates.
    """
    serializer_class = EmergencyAlertSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser or user.role in ['admin', 'security']:
            return EmergencyAlert.objects.all()
        # Students can only see their own raised alerts
        return EmergencyAlert.objects.filter(student=user)

    def perform_create(self, serializer):
        alert = serializer.save()
        # Dispatch notifications asynchronously-safe: never let notification failure
        # crash the SOS creation. The alert is ALWAYS saved to DB first.
        try:
            SOSDispatchService.dispatch_sos_alert(alert)
        except Exception as e:
            import logging
            logging.getLogger(__name__).error(
                "SOS alert #%s saved but dispatch failed: %s", alert.id, str(e)
            )
        # Always return after saving — alert exists regardless of dispatch result
        return alert

    @action(detail=True, methods=['post'], url_path='assign-security')
    def assign_security(self, request, pk=None):
        """
        Assigns a security staff member to this emergency alert and sets priority.
        """
        alert = self.get_object()
        user = request.user
        
        # Security staff can self-assign, Admin can assign anyone with role='security'
        staff_id = request.data.get('staff_id')
        priority = request.data.get('priority')
        
        if priority in ['Low', 'Medium', 'High']:
            alert.priority = priority
            
        if user.role == 'security':
            alert.assigned_staff = user
            alert.status = STATUS_ACCEPTED
        elif user.role == 'admin' or user.is_superuser:
            if not staff_id:
                return Response({'status': 'error', 'message': 'staff_id is required.'}, status=status.HTTP_400_BAD_REQUEST)
            staff = User.objects.filter(id=staff_id, role='security').first()
            if not staff:
                return Response({'status': 'error', 'message': 'Invalid security staff ID.'}, status=status.HTTP_400_BAD_REQUEST)
            alert.assigned_staff = staff
            alert.status = STATUS_ACCEPTED
        else:
            return Response({'status': 'error', 'message': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
            
        alert.save()
        
        # Determine notification message based on priority
        sms_msg = "Your emergency SOS alert has been received. Security dispatch has been initiated."
        if alert.priority == 'High':
            sms_msg = "Assistance will be there for you immediately."
        elif alert.priority == 'Medium':
            sms_msg = "Assistance is dispatched and will arrive shortly."
        elif alert.priority == 'Low':
            sms_msg = "Security has been notified of your request and is monitoring."
            
        # Send SMS via Fast2SMS
        from common.services import SMSService
        if alert.student.phone_number:
            SMSService.send_sms(phone_number=alert.student.phone_number, message=sms_msg)
        
        # Dispatch notification about assignment
        from notifications.services import NotificationService
        from notifications.constants import NOTIF_TYPE_SOS
        
        staff_name = alert.assigned_staff.full_name if alert.assigned_staff else "assigned responder"
        NotificationService.notify_user(
            user=alert.student,
            title="Security Officer Dispatched",
            message=f"Officer {staff_name} has accepted your emergency request. {sms_msg}",
            notif_type=NOTIF_TYPE_SOS,
            data={'alert_id': alert.id}
        )
        
        return Response({
            'status': 'success',
            'message': 'Security staff assigned successfully.',
            'data': EmergencyAlertSerializer(alert).data
        })

    @action(detail=True, methods=['post'], url_path='update-status')
    def update_status(self, request, pk=None):
        """
        Updates the safety status of the emergency alert.
        """
        alert = self.get_object()
        new_status = request.data.get('status')
        user = request.user
        
        if new_status not in [STATUS_PENDING, STATUS_ACCEPTED, STATUS_ON_THE_WAY, STATUS_RESOLVED, STATUS_CANCELLED]:
            return Response({'status': 'error', 'message': 'Invalid status choice.'}, status=status.HTTP_400_BAD_REQUEST)
            
        # Permission logic
        if new_status == STATUS_CANCELLED:
            # Student can cancel their own, Admins can cancel any
            if alert.student != user and user.role != 'admin' and not user.is_superuser:
                return Response({'status': 'error', 'message': 'Only the student can cancel this SOS alert.'}, status=status.HTTP_403_FORBIDDEN)
        else:
            # Only security staff or admins can update to other states
            if user.role not in ['security', 'admin'] and not user.is_superuser:
                return Response({'status': 'error', 'message': 'Only safety staff can update status.'}, status=status.HTTP_403_FORBIDDEN)
                
        alert.status = new_status
        alert.save()
        
        # Notify student/officers
        from notifications.services import NotificationService
        from notifications.constants import NOTIF_TYPE_SOS
        NotificationService.notify_user(
            user=alert.student,
            title=f"SOS Status Updated: {new_status}",
            message=f"Your emergency alert status is now: {new_status}.",
            notif_type=NOTIF_TYPE_SOS,
            data={'alert_id': alert.id}
        )
        
        return Response({
            'status': 'success',
            'message': f'Alert status transitioned to {new_status}.',
            'data': EmergencyAlertSerializer(alert).data
        })

    @action(detail=False, methods=['get'], url_path='export-pdf')
    def export_pdf(self, request):
        """
        Generates and downloads a PDF of the SOS Dispatch History.
        """
        import io
        from django.http import HttpResponse
        from reportlab.lib.pagesizes import letter, landscape
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib import colors
        
        # Security permission check
        user = request.user
        if user.role != 'admin' and not user.is_superuser:
            return Response({'status': 'error', 'message': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
            
        alerts = EmergencyAlert.objects.all().order_by('-created_at')
        
        buffer = io.BytesIO()
        # Set up landscape page. letter is 8.5 x 11 inches. Landscape is 11 x 8.5.
        doc = SimpleDocTemplate(buffer, pagesize=landscape(letter), rightMargin=30, leftMargin=30, topMargin=30, bottomMargin=30)
        story = []
        
        # Styles
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'TitleStyle',
            parent=styles['Heading1'],
            fontSize=20,
            leading=24,
            textColor=colors.HexColor('#1e3a8a'),
            spaceAfter=10
        )
        subtitle_style = ParagraphStyle(
            'SubtitleStyle',
            parent=styles['Normal'],
            fontSize=9,
            leading=12,
            textColor=colors.HexColor('#64748b'),
            spaceAfter=15
        )
        cell_style = ParagraphStyle(
            'CellStyle',
            parent=styles['Normal'],
            fontSize=8,
            leading=10
        )
        header_style = ParagraphStyle(
            'HeaderStyle',
            parent=styles['Normal'],
            fontSize=9,
            leading=11,
            textColor=colors.white,
            fontName='Helvetica-Bold'
        )
        
        story.append(Paragraph("ShieldCampus - SOS Emergency Dispatch History", title_style))
        story.append(Paragraph(f"Generated on: {timezone.now().strftime('%Y-%m-%d %H:%M:%S')} | Target: Security Audit Log", subtitle_style))
        story.append(Spacer(1, 10))
        
        headers = ["ID", "Student", "Emergency Type", "Location / Address", "Status", "Priority", "Responder", "Time"]
        data = [[Paragraph(h, header_style) for h in headers]]
        
        for a in alerts:
            student_name = a.student.full_name if a.student else "Unknown"
            loc = f"({a.latitude}, {a.longitude})<br/>{a.address or 'N/A'}"
            status_text = a.status
            priority_text = a.priority
            responder = a.assigned_staff.full_name if a.assigned_staff else "Unassigned"
            time_str = a.created_at.strftime('%Y-%m-%d %H:%M')
            
            row = [
                str(a.id),
                student_name,
                a.emergency_type,
                loc,
                status_text,
                priority_text,
                responder,
                time_str
            ]
            data.append([Paragraph(str(item), cell_style) for item in row])
            
        # Page landscape letter is 792 width. Margin is 60. Printable width is 732.
        col_widths = [30, 100, 100, 200, 80, 60, 100, 62]
        t = Table(data, colWidths=col_widths, repeatRows=1)
        
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1e3a8a')),
            ('ALIGN', (0,0), (-1,-1), 'LEFT'),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('BOTTOMPADDING', (0,0), (-1,0), 6),
            ('TOPPADDING', (0,0), (-1,0), 6),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
            ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8fafc')]),
            ('TOPPADDING', (0,1), (-1,-1), 5),
            ('BOTTOMPADDING', (0,1), (-1,-1), 5),
        ]))
        
        story.append(t)
        doc.build(story)
        
        pdf = buffer.getvalue()
        buffer.close()
        
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="sos_dispatch_history.pdf"'
        response.write(pdf)
        return response

    @action(detail=False, methods=['get'], url_path='stats')
    def stats(self, request):
        """
        Returns count of active and resolved SOS alerts across the campus for risk calculations.
        """
        active_count = EmergencyAlert.objects.filter(
            status__in=['Pending', 'Accepted', 'On The Way']
        ).count()
        resolved_count = EmergencyAlert.objects.filter(
            status='Resolved'
        ).count()
        
        if active_count == 0:
            risk_percent = 15
        else:
            risk_percent = min(15 + (active_count * 20), 100)
            
        if risk_percent < 25:
            risk_label = "Very Low Risk"
            risk_color = "emerald"
        elif risk_percent < 50:
            risk_label = "Low Risk"
            risk_color = "blue"
        elif risk_percent < 75:
            risk_label = "Medium Risk"
            risk_color = "amber"
        else:
            risk_label = "High Risk"
            risk_color = "red"
            
        return Response({
            'status': 'success',
            'data': {
                'active_sos': active_count,
                'resolved_sos': resolved_count,
                'risk_percent': risk_percent,
                'risk_label': risk_label,
                'risk_color': risk_color
            }
        })


class UserLocationViewSet(viewsets.ViewSet):
    """
    API endpoints for updating user GPS location, retrieval, and nearby security tracking.
    """
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=False, methods=['post'], url_path='update')
    def update_location(self, request):
        serializer = UserLocationSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response({
                'status': 'success',
                'message': 'Location coordinate updated successfully.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response({
            'status': 'error',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'], url_path='current')
    def current_location(self, request):
        """
        Retrieves current user's or specific target user's latest location.
        """
        user_id = request.query_params.get('user_id')
        target_user = request.user
        
        if user_id:
            if request.user.role not in ['admin', 'security'] and not request.user.is_superuser:
                return Response({'status': 'error', 'message': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
            target_user = User.objects.filter(id=user_id).first()
            if not target_user:
                return Response({'status': 'error', 'message': 'User not found.'}, status=status.HTTP_404_NOT_FOUND)
                
        loc = UserLocation.objects.filter(user=target_user).first()
        if not loc:
            return Response({
                'status': 'error',
                'message': 'No location data recorded for this user.'
            }, status=status.HTTP_404_NOT_FOUND)
            
        return Response({
            'status': 'success',
            'data': UserLocationSerializer(loc).data
        })

    @action(detail=False, methods=['get'], url_path='history')
    def location_history(self, request):
        """
        Retrieves location logs.
        """
        user_id = request.query_params.get('user_id')
        target_user = request.user
        
        if user_id:
            if request.user.role not in ['admin', 'security'] and not request.user.is_superuser:
                return Response({'status': 'error', 'message': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
            target_user = User.objects.filter(id=user_id).first()
            if not target_user:
                return Response({'status': 'error', 'message': 'User not found.'}, status=status.HTTP_404_NOT_FOUND)
                
        locs = UserLocation.objects.filter(user=target_user)[:50] # Limit to 50 logs
        return Response({
            'status': 'success',
            'data': UserLocationSerializer(locs, many=True).data
        })

    @action(detail=False, methods=['get'], url_path='nearby-staff')
    def nearby_security_staff(self, request):
        """
        Identifies active security staff located near the requester's coordinates.
        Requester provides current coordinates or uses their database location.
        """
        lat = request.query_params.get('latitude')
        lon = request.query_params.get('longitude')
        
        if not lat or not lon:
            # Fallback to current user location
            my_loc = UserLocation.objects.filter(user=request.user).first()
            if not my_loc:
                return Response({
                    'status': 'error',
                    'message': 'No coordinates supplied, and user has no location history.'
                }, status=status.HTTP_400_BAD_REQUEST)
            lat, lon = my_loc.latitude, my_loc.longitude
            
        try:
            lat = float(lat)
            lon = float(lon)
        except ValueError:
            return Response({'status': 'error', 'message': 'Invalid coordinates format.'}, status=status.HTTP_400_BAD_REQUEST)
            
        # Fetch active security staff who updated location in the last 1 hour
        active_cutoff = timezone.now() - timedelta(hours=1)
        staff_locations = UserLocation.objects.filter(
            user__role='security',
            timestamp__gte=active_cutoff
        )
        
        # Keep only the latest entry per officer
        latest_officer_locs = {}
        for l in staff_locations:
            if l.user_id not in latest_officer_locs or l.timestamp > latest_officer_locs[l.user_id].timestamp:
                latest_officer_locs[l.user_id] = l
                
        nearby_officers = []
        for staff_id, loc in latest_officer_locs.items():
            dist = calculate_haversine_distance(lat, lon, loc.latitude, loc.longitude)
            # Threshold: 2000 meters (2km)
            if dist <= 2000.0:
                nearby_officers.append({
                    'officer': UserShortSerializer(loc.user).data,
                    'latitude': float(loc.latitude),
                    'longitude': float(loc.longitude),
                    'distance_meters': round(dist, 2),
                    'last_updated': loc.timestamp
                })
                
        # Sort by distance
        nearby_officers.sort(key=lambda x: x['distance_meters'])
        
        return Response({
            'status': 'success',
            'data': nearby_officers
        })

    @action(detail=False, methods=['get'], url_path='safe-route')
    def safe_route(self, request):
        """
        OpenStreetMap / Leaflet Route Simulator API.
        Given target coordinates, return routing waypoints prioritizing safe, well-lit corridors.
        """
        lat = request.query_params.get('latitude')
        lon = request.query_params.get('longitude')
        
        if not lat or not lon:
            return Response({'status': 'error', 'message': 'Coordinates latitude and longitude required.'}, status=status.HTTP_400_BAD_REQUEST)
            
        # Simulating waypoints around the student coordinate
        try:
            lat = float(lat)
            lon = float(lon)
        except ValueError:
            return Response({'status': 'error', 'message': 'Invalid coordinates.'}, status=status.HTTP_400_BAD_REQUEST)
            
        # Static Mock Safe Waypoints representing a lit pathway
        waypoints = [
            {'name': 'Current Location', 'latitude': lat, 'longitude': lon},
            {'name': 'Safe Zone 1 - Library Entrance (Well Lit)', 'latitude': lat + 0.001, 'longitude': lon + 0.001},
            {'name': 'Safe Zone 2 - Security Hub A', 'latitude': lat + 0.002, 'longitude': lon + 0.0015},
            {'name': 'Destination - Admin Block Safety Gate', 'latitude': lat + 0.003, 'longitude': lon + 0.002}
        ]
        
        return Response({
            'status': 'success',
            'map_engine': 'OpenStreetMap / Leaflet',
            'route_safety_rating': 'Highly Safe (Constant patrol & CCTV)',
            'data': waypoints
        })

    @action(detail=False, methods=['get'], url_path='all-current')
    def all_current_locations(self, request):
        """
        Retrieves the latest location for all active students and staff.
        """
        if request.user.role not in ['admin', 'security'] and not request.user.is_superuser:
            return Response({'status': 'error', 'message': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
            
        from django.db.models import Max
        latest_ids = UserLocation.objects.values('user').annotate(max_id=Max('id')).values_list('max_id', flat=True)
        locs = UserLocation.objects.filter(id__in=latest_ids).select_related('user')
        serializer = UserLocationSerializer(locs, many=True)
        return Response({
            'status': 'success',
            'data': serializer.data
        })
