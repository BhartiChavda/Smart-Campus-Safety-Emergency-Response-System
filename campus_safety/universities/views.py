from rest_framework import viewsets, permissions, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import University
from .serializers import UniversitySerializer
from common.permissions import IsAdminUser

class UniversityViewSet(viewsets.ModelViewSet):
    """
    API viewset for viewing and managing universities.
    """
    queryset = University.objects.all()
    serializer_class = UniversitySerializer
    pagination_class = None
    
    # Enable search and filter
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'state', 'city', 'type']
    ordering_fields = ['name', 'established']
    ordering = ['name']

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy', 'sync_kaggle']:
            return [IsAdminUser()]
        return [permissions.IsAuthenticated()]

    @action(detail=False, methods=['post'], url_path='sync-kaggle')
    def sync_kaggle(self, request):
        try:
            from django.core.management import call_command
            call_command('import_universities')
            return Response({
                'status': 'success',
                'message': 'Universities synchronized successfully with Kaggle dataset.'
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                'status': 'error',
                'message': f'Failed to synchronize: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

