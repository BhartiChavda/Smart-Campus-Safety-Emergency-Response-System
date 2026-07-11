from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Scholarship
from .serializers import ScholarshipSerializer
from common.permissions import IsAdminUser

class ScholarshipViewSet(viewsets.ModelViewSet):
    """
    API viewset for viewing and managing scholarship opportunities.
    """
    queryset = Scholarship.objects.all()
    serializer_class = ScholarshipSerializer
    
    # Enable search and filter
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'provider', 'description', 'eligibility']
    ordering_fields = ['deadline', 'created_at']
    ordering = ['deadline']

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser or user.role == 'admin':
            return Scholarship.objects.all()
        return Scholarship.objects.filter(is_active=True)

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdminUser()]
        return [permissions.IsAuthenticated()]
