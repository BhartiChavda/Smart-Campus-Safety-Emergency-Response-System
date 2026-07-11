from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Job
from .serializers import JobSerializer
from common.permissions import IsAdminUser

class JobViewSet(viewsets.ModelViewSet):
    """
    API viewset for browsing and managing job vacancies.
    """
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    
    # Enable search and filter
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'company', 'description', 'requirements', 'location']
    ordering_fields = ['created_at', 'title']
    ordering = ['-created_at']

    def get_queryset(self):
        # Only admins can view inactive jobs
        user = self.request.user
        if user.is_superuser or user.role == 'admin':
            return Job.objects.all()
        return Job.objects.filter(is_active=True)

    def get_permissions(self):
        # Restrict write operations to Admin users
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdminUser()]
        return [permissions.IsAuthenticated()]
