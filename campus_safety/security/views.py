from rest_framework import views, permissions, status
from rest_framework.response import Response
from django.db.models import Avg, F
from django.utils import timezone
from datetime import timedelta

# Cross-module imports
from emergency.models import EmergencyAlert
from emergency.serializers import EmergencyAlertSerializer
from incidents.models import Incident
from incidents.serializers import IncidentSerializer

class SecurityDashboardView(views.APIView):
    """
    Dashboard API for safety responders (Security Staff).
    Exposes assigned SOS alerts, open pending SOS emergencies, and active cases.
    """
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user = request.user
        
        # Verify role permission
        if user.role not in ['security', 'admin'] and not user.is_superuser:
            return Response({
                'status': 'error',
                'message': 'Access restricted to security staff portal.'
            }, status=status.HTTP_403_FORBIDDEN)
            
        # 1. Active Emergency alerts assigned to the current responder
        my_assigned_sos = EmergencyAlert.objects.filter(
            assigned_staff=user,
            status__in=['Accepted', 'On The Way']
        )
        
        # 2. General unassigned emergency alerts (Pending)
        unassigned_sos = EmergencyAlert.objects.filter(
            assigned_staff=None,
            status='Pending'
        )
        
        # 3. Active Incident cases assigned to this officer for investigation
        my_assigned_incidents = Incident.objects.filter(
            assigned_staff=user,
            status='Under Investigation'
        )

        return Response({
            'status': 'success',
            'data': {
                'assigned_sos': EmergencyAlertSerializer(my_assigned_sos, many=True).data,
                'unassigned_sos': EmergencyAlertSerializer(unassigned_sos, many=True).data,
                'assigned_incidents': IncidentSerializer(my_assigned_incidents, many=True, context={'request': request}).data
            }
        })


class SecurityMetricsView(views.APIView):
    """
    Safety response speed and metrics indicators for the active security staff.
    """
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user = request.user
        if user.role not in ['security', 'admin'] and not user.is_superuser:
            return Response({
                'status': 'error',
                'message': 'Access denied.'
            }, status=status.HTTP_403_FORBIDDEN)
            
        # Calculate totals
        resolved_alerts = EmergencyAlert.objects.filter(assigned_staff=user, status='Resolved')
        resolved_alerts_count = resolved_alerts.count()
        
        resolved_incidents_count = Incident.objects.filter(assigned_staff=user, status='Resolved').count()
        
        # Calculate real response time (updated_at - created_at)
        total_time_minutes = 0.0
        avg_response = 4.5  # Default baseline response speed in minutes
        
        if resolved_alerts_count > 0:
            times = []
            for alert in resolved_alerts:
                delta = alert.updated_at - alert.created_at
                times.append(delta.total_seconds() / 60.0)
            avg_response = round(sum(times) / len(times), 2)
            
        # Safety rating indicators
        if avg_response <= 3.0:
            rating = "Outstanding"
        elif avg_response <= 5.0:
            rating = "Excellent"
        elif avg_response <= 8.0:
            rating = "Good"
        else:
            rating = "Satisfactory"

        return Response({
            'status': 'success',
            'data': {
                'officer_name': user.full_name,
                'total_resolved_emergencies': resolved_alerts_count,
                'total_resolved_incidents': resolved_incidents_count,
                'average_response_time_minutes': avg_response,
                'safety_rating': rating
            }
        })
