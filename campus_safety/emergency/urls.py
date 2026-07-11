from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EmergencyAlertViewSet, UserLocationViewSet

router = DefaultRouter()
router.register(r'sos', EmergencyAlertViewSet, basename='emergency-alert')
router.register(r'location', UserLocationViewSet, basename='user-location')

urlpatterns = [
    path('', include(router.urls)),
]
