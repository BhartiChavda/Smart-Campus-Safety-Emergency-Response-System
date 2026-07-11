from django.urls import path
from .views import SecurityDashboardView, SecurityMetricsView

urlpatterns = [
    path('dashboard/', SecurityDashboardView.as_view(), name='security_dashboard'),
    path('metrics/', SecurityMetricsView.as_view(), name='security_metrics'),
]
