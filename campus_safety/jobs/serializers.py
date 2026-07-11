from rest_framework import serializers
from .models import Job

class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = ('id', 'title', 'company', 'location', 'description', 'requirements', 'salary', 'experience_level', 'type', 'is_active', 'created_at')
