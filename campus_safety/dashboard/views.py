from rest_framework import views, permissions, status
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from django.db.models import Count
from django.utils import timezone
from datetime import timedelta

# Cross-module imports
from emergency.models import EmergencyAlert
from incidents.models import Incident
from common.permissions import IsAdminOrSecurityStaffUser

User = get_user_model()

class AdminDashboardAnalyticsView(views.APIView):
    """
    Exposes metrics, distributions, and weekly charts data for administrators and security staff.
    """
    permission_classes = [permissions.IsAuthenticated, IsAdminOrSecurityStaffUser]

    def get(self, request):
        # 1. User metrics
        user_counts = User.objects.values('role').annotate(count=Count('id'))
        users_summary = {
            'total': User.objects.count(),
            'students': 0,
            'security_staff': 0,
            'admins': 0,
            'parents': 0
        }
        for uc in user_counts:
            role = uc['role']
            if role == 'student':
                users_summary['students'] = uc['count']
            elif role == 'security':
                users_summary['security_staff'] = uc['count']
            elif role == 'admin':
                users_summary['admins'] = uc['count']
            elif role == 'parent':
                users_summary['parents'] = uc['count']

        # 2. Emergency Alerts summary
        alert_status_counts = EmergencyAlert.objects.values('status').annotate(count=Count('id'))
        alerts_summary = {
            'total': EmergencyAlert.objects.count(),
            'Pending': 0,
            'Accepted': 0,
            'On The Way': 0,
            'Resolved': 0,
            'Cancelled': 0
        }
        for asc in alert_status_counts:
            alerts_summary[asc['status']] = asc['count']

        # 3. Incidents summary
        incident_status_counts = Incident.objects.values('status').annotate(count=Count('id'))
        incidents_summary = {
            'total': Incident.objects.count(),
            'Pending': 0,
            'Under Investigation': 0,
            'Resolved': 0,
            'Dismissed': 0
        }
        for isc in incident_status_counts:
            incidents_summary[isc['status']] = isc['count']

        # 4. Incident Category & Severity distribution
        category_distribution = Incident.objects.values('category').annotate(count=Count('id'))
        severity_distribution = Incident.objects.values('severity').annotate(count=Count('id'))

        # 5. Weekly trend datasets (Last 7 days)
        today = timezone.now().date()
        weekly_trend = []
        for i in range(6, -1, -1):
            day = today - timedelta(days=i)
            day_start = timezone.make_aware(timezone.datetime.combine(day, timezone.datetime.min.time()))
            day_end = timezone.make_aware(timezone.datetime.combine(day, timezone.datetime.max.time()))
            
            alerts_count = EmergencyAlert.objects.filter(created_at__range=(day_start, day_end)).count()
            incidents_count = Incident.objects.filter(created_at__range=(day_start, day_end)).count()
            
            weekly_trend.append({
                'date': day.strftime('%Y-%m-%d'),
                'alerts': alerts_count,
                'incidents': incidents_count
            })

        # Flatten severity distribution into a simple label->count dict
        incidents_by_severity = {s['severity']: s['count'] for s in severity_distribution}

        return Response({
            'status': 'success',
            'data': {
                'users_metrics': users_summary,
                'emergency_alerts': alerts_summary,
                'incidents': incidents_summary,
                'incidents_by_severity': incidents_by_severity,
                'distributions': {
                    'category': list(category_distribution),
                    'severity': list(severity_distribution)
                },
                'weekly_trend': weekly_trend
            }
        })
