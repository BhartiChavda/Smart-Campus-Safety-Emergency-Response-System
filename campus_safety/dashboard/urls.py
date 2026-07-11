from django.urls import path
from .views import AdminDashboardAnalyticsView

urlpatterns = [
    path('analytics/', AdminDashboardAnalyticsView.as_view(), name='admin_analytics'),
]
