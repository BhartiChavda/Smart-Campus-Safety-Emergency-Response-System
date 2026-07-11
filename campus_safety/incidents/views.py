from rest_framework import viewsets, status, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from .models import Incident
from .serializers import IncidentSerializer
from .constants import STATUS_RESOLVED, STATUS_INVESTIGATING
from common.permissions import IsAdminOrSecurityStaffUser, IsOwnerOrAdminOrSecurity

class IncidentViewSet(viewsets.ModelViewSet):
    """
    API endpoints for filing, researching, and resolving campus incident reports.
    """
    serializer_class = IncidentSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    # Configure filtering, search, and ordering
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'description', 'location']
    ordering_fields = ['created_at', 'severity']
    ordering = ['-created_at']

    def get_queryset(self):
        user = self.request.user
        
        # Admins and security staff can view all reports
        if user.is_superuser or user.role in ['admin', 'security']:
            return Incident.objects.all()
            
        # Students can view non-anonymous incidents or their own anonymous ones
        return Incident.objects.filter(
            Q(anonymous=False) | Q(student=user)
        )

    def get_permissions(self):
        if self.action in ['destroy']:
            # Only admin can delete reports
            return [IsAdminOrSecurityStaffUser()]
        return super().get_permissions()

    @action(detail=True, methods=['post'], url_path='resolve', permission_classes=[IsAdminOrSecurityStaffUser])
    def resolve_incident(self, request, pk=None):
        """
        Marks an incident as resolved. Available only to security staff or admins.
        """
        incident = self.get_object()
        incident.status = STATUS_RESOLVED
        incident.save()
        
        # Notify the reporter if not anonymous
        if incident.student and not incident.anonymous:
            from notifications.services import NotificationService
            from notifications.constants import NOTIF_TYPE_INCIDENT
            NotificationService.notify_user(
                user=incident.student,
                title="Incident Resolved",
                message=f"Your reported incident '{incident.title}' has been marked as resolved.",
                notif_type=NOTIF_TYPE_INCIDENT,
                data={'incident_id': incident.id}
            )
            
        return Response({
            'status': 'success',
            'message': 'Incident has been successfully resolved.',
            'data': IncidentSerializer(incident).data
        })

    @action(detail=True, methods=['post'], url_path='assign', permission_classes=[IsAdminOrSecurityStaffUser])
    def assign_staff(self, request, pk=None):
        """
        Assigns a security officer to investigate this incident.
        """
        incident = self.get_object()
        staff_id = request.data.get('staff_id')
        
        if not staff_id:
            # Self-assign
            incident.assigned_staff = request.user
        else:
            from django.contrib.auth import get_user_model
            User = get_user_model()
            staff = User.objects.filter(id=staff_id, role='security').first()
            if not staff:
                return Response({'status': 'error', 'message': 'Invalid security staff ID.'}, status=status.HTTP_400_BAD_REQUEST)
            incident.assigned_staff = staff
            
        incident.status = STATUS_INVESTIGATING
        incident.save()
        
        return Response({
            'status': 'success',
            'message': f"Incident assigned to {incident.assigned_staff.full_name}.",
            'data': IncidentSerializer(incident).data
        })

    @action(detail=False, methods=['get'], url_path='export-pdf', permission_classes=[IsAdminOrSecurityStaffUser])
    def export_pdf(self, request):
        """
        Generates and downloads a PDF of the Incident Audit Roster.
        """
        import io
        from django.http import HttpResponse
        from django.utils import timezone
        from reportlab.lib.pagesizes import letter, landscape
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib import colors

        incidents = Incident.objects.all().order_by('-created_at')

        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=landscape(letter),
                                rightMargin=30, leftMargin=30, topMargin=30, bottomMargin=30)
        story = []
        styles = getSampleStyleSheet()

        title_style = ParagraphStyle('TitleStyle', parent=styles['Heading1'],
                                     fontSize=18, textColor=colors.HexColor('#1e3a8a'), spaceAfter=8)
        subtitle_style = ParagraphStyle('SubtitleStyle', parent=styles['Normal'],
                                        fontSize=9, textColor=colors.HexColor('#64748b'), spaceAfter=14)
        cell_style = ParagraphStyle('CellStyle', parent=styles['Normal'], fontSize=8, leading=10)
        header_style = ParagraphStyle('HeaderStyle', parent=styles['Normal'],
                                      fontSize=9, textColor=colors.white, fontName='Helvetica-Bold')

        story.append(Paragraph("ShieldCampus — Incident Audit Roster", title_style))
        story.append(Paragraph(
            f"Generated: {timezone.now().strftime('%Y-%m-%d %H:%M:%S')} | Total Incidents: {incidents.count()}",
            subtitle_style))
        story.append(Spacer(1, 10))

        table_data = [[
            Paragraph("ID", header_style),
            Paragraph("Title", header_style),
            Paragraph("Category", header_style),
            Paragraph("Severity", header_style),
            Paragraph("Status", header_style),
            Paragraph("Reporter", header_style),
            Paragraph("Location", header_style),
            Paragraph("Reported At", header_style),
        ]]

        for inc in incidents:
            reporter = inc.student.full_name if inc.student else ("Anonymous" if inc.anonymous else "Unknown")
            table_data.append([
                Paragraph(str(inc.id), cell_style),
                Paragraph(inc.title[:50], cell_style),
                Paragraph(inc.category or "N/A", cell_style),
                Paragraph(inc.severity or "N/A", cell_style),
                Paragraph(inc.status, cell_style),
                Paragraph(reporter, cell_style),
                Paragraph((inc.location or "N/A")[:40], cell_style),
                Paragraph(inc.created_at.strftime('%Y-%m-%d %H:%M') if inc.created_at else "N/A", cell_style),
            ])

        col_widths = [35, 140, 90, 70, 80, 100, 110, 100]
        tbl = Table(table_data, colWidths=col_widths, repeatRows=1)
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3a8a')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8fafc')]),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#e2e8f0')),
            ('FONTSIZE', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 4),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
            ('LEFTPADDING', (0, 0), (-1, -1), 6),
            ('RIGHTPADDING', (0, 0), (-1, -1), 6),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        story.append(tbl)
        doc.build(story)

        buffer.seek(0)
        response = HttpResponse(buffer, content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="Incident_Audit_Roster.pdf"'
        return response

    @action(detail=False, methods=['post'], url_path='analyze-scenario')
    def analyze_scenario(self, request):
        import json
        import logging
        from django.conf import settings
        
        logger = logging.getLogger(__name__)
        scenario = request.data.get('scenario')
        if not scenario:
            return Response({'status': 'error', 'message': 'Scenario is required.'}, status=status.HTTP_400_BAD_REQUEST)
        
        api_key = getattr(settings, 'GEMINI_API_KEY', None)
        prompt = (
            f"You are a campus safety threat analyzer. Evaluate this scenario:\n"
            f"Scenario: {scenario}\n\n"
            f"Respond strictly with a JSON object in this format:\n"
            f"{{\n"
            f"  \"risk_level\": \"Low\" or \"Medium\" or \"High\" or \"Critical\",\n"
            f"  \"recommended_action\": \"Specific instructions for security dispatchers\",\n"
            f"  \"emergency_score\": 1 to 10 integer rating,\n"
            f"  \"suggestions\": \"Precautions or advice for students nearby\"\n"
            f"}}\n"
            f"Do not include any other explanations, formatting, or markdown backticks."
        )
        
        analysis_data = None
        if api_key:
            try:
                from google import genai
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model='gemini-1.5-flash',
                    contents=prompt,
                )
                raw_text = response.text.strip()
                if raw_text.startswith("```"):
                    lines = raw_text.split("\n")
                    if lines[0].startswith("```json"):
                        raw_text = "\n".join(lines[1:-1])
                    elif lines[0].startswith("```"):
                        raw_text = "\n".join(lines[1:-1])
                analysis_data = json.loads(raw_text)
            except Exception as e:
                logger.error("Gemini Scenario Analysis failed: %s", str(e))
                
        if not analysis_data:
            # Simple fallback
            desc = scenario.lower()
            if any(w in desc for w in ['fire', 'smoke', 'weapon', 'gun', 'knife', 'bomb', 'kill']):
                analysis_data = {
                    'risk_level': 'Critical',
                    'recommended_action': 'Dispatch immediate emergency rescue team.',
                    'emergency_score': 9,
                    'suggestions': 'Evacuate the area immediately. Stay safe.'
                }
            elif any(w in desc for w in ['fight', 'bully', 'harass', 'theft', 'broke']):
                analysis_data = {
                    'risk_level': 'High',
                    'recommended_action': 'Notify security patrollers to respond immediately.',
                    'emergency_score': 7,
                    'suggestions': 'Avoid confrontation and report your location.'
                }
            elif any(w in desc for w in ['suspicious', 'lost', 'damage']):
                analysis_data = {
                    'risk_level': 'Medium',
                    'recommended_action': 'Schedule patrol check at location.',
                    'emergency_score': 4,
                    'suggestions': 'Stay alert and report updates if needed.'
                }
            else:
                analysis_data = {
                    'risk_level': 'Low',
                    'recommended_action': 'Log incident and monitor status.',
                    'emergency_score': 2,
                    'suggestions': 'Stay alert and report updates if conditions change.'
                }
                
        return Response({
            'status': 'success',
            'data': analysis_data
        })

    @action(detail=False, methods=['get'], url_path='export-pdf')
    def export_pdf(self, request):
        """
        Generates and downloads a PDF of the Incident Audit Roster.
        """
        import io
        from django.http import HttpResponse
        from django.utils import timezone
        from reportlab.lib.pagesizes import letter, landscape
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib import colors
        
        # Security permission check
        user = request.user
        if user.role != 'admin' and not user.is_superuser:
            return Response({'status': 'error', 'message': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
            
        incidents = Incident.objects.all().order_by('-created_at')
        
        buffer = io.BytesIO()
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
        
        story.append(Paragraph("ShieldCampus - Incident Audit Roster", title_style))
        story.append(Paragraph(f"Generated on: {timezone.now().strftime('%Y-%m-%d %H:%M:%S')} | Target: Administrative Audit Logs", subtitle_style))
        story.append(Spacer(1, 10))
        
        headers = ["ID", "Category", "Title", "Description", "Location", "Severity", "Reporter", "Responder", "Status", "Date"]
        data = [[Paragraph(h, header_style) for h in headers]]
        
        for inc in incidents:
            category = inc.category
            title = inc.title
            desc = inc.description or 'No description'
            loc = inc.location or 'N/A'
            severity = inc.severity
            reporter = "Anonymous" if inc.anonymous else (inc.student.full_name if inc.student else "Unknown")
            responder = inc.assigned_staff.full_name if inc.assigned_staff else "Unassigned"
            status_val = inc.status
            date_str = inc.created_at.strftime('%Y-%m-%d %H:%M')
            
            row = [
                str(inc.id),
                category,
                title,
                desc,
                loc,
                severity,
                reporter,
                responder,
                status_val,
                date_str
            ]
            data.append([Paragraph(str(item), cell_style) for item in row])
            
        # Landscape letter width: 792. Margins: 60. Printable width: 732.
        col_widths = [30, 70, 80, 150, 70, 50, 70, 70, 60, 82]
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
        response['Content-Disposition'] = 'attachment; filename="incident_audit_roster.pdf"'
        response.write(pdf)
        return response

