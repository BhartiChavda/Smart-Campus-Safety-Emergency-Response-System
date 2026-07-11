from rest_framework import viewsets, permissions, views, status
from rest_framework.response import Response
from .models import EmergencyContact
from .serializers import EmergencyContactSerializer

# Cross-module imports for Dashboard Aggregator
from emergency.models import EmergencyAlert
from emergency.serializers import EmergencyAlertSerializer
from incidents.models import Incident
from incidents.serializers import IncidentSerializer
from notifications.models import Notification
from notifications.serializers import NotificationSerializer
from career.models import CareerGuidanceResult
from career.serializers import CareerGuidanceResultSerializer

class EmergencyContactViewSet(viewsets.ModelViewSet):
    """
    API endpoints for student personal emergency contacts.
    """
    serializer_class = EmergencyContactSerializer
    permission_classes = [permissions.IsAuthenticated]
    pagination_class = None

    def get_queryset(self):
        # Students can only view their own emergency contacts
        return EmergencyContact.objects.filter(student=self.request.user)


class StudentDashboardView(views.APIView):
    """
    Unified Student Portal Dashboard data aggregator.
    """
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user = request.user
        
        # Verify user is a student (or admin/staff debugging)
        if user.role != 'student' and not user.is_superuser and user.role != 'admin':
            return Response({
                'status': 'error',
                'message': 'Access restricted to student accounts.'
            }, status=status.HTTP_403_FORBIDDEN)
            
        # 1. Fetch Active SOS Alerts raised by this student
        active_sos = EmergencyAlert.objects.filter(
            student=user,
            status__in=['Pending', 'Accepted', 'On The Way']
        )
        
        # 2. Fetch recent incidents filed by this student
        recent_incidents = Incident.objects.filter(student=user)[:5]
        
        # 3. Fetch recent notifications
        recent_notifications = Notification.objects.filter(user=user, read_status=False)[:5]
        unread_notif_count = Notification.objects.filter(user=user, read_status=False).count()
        
        # 4. Fetch latest career guidance recommendation
        latest_career = CareerGuidanceResult.objects.filter(student=user).first()
        
        # 5. Fetch contacts count
        contacts_count = EmergencyContact.objects.filter(student=user).count()

        # Serialization
        return Response({
            'status': 'success',
            'data': {
                'profile': {
                    'username': user.username,
                    'full_name': user.full_name,
                    'role': user.role,
                    'department': user.department,
                    'academic_year': user.academic_year,
                    'blood_group': user.blood_group
                },
                'active_sos': EmergencyAlertSerializer(active_sos, many=True).data,
                'recent_incidents': IncidentSerializer(recent_incidents, many=True, context={'request': request}).data,
                'unread_notifications_count': unread_notif_count,
                'recent_notifications': NotificationSerializer(recent_notifications, many=True).data,
                'latest_career_guidance': CareerGuidanceResultSerializer(latest_career).data if latest_career else None,
                'registered_contacts_count': contacts_count
            }
        })
