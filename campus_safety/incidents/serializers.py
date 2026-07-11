from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Incident, IncidentAIAnalysis
from accounts.serializers import UserProfileSerializer

User = get_user_model()

class UserShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'full_name', 'phone_number', 'role')


class IncidentAIAnalysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = IncidentAIAnalysis
        fields = ('risk_level', 'recommended_action', 'emergency_score', 'suggestions', 'created_at')


class IncidentSerializer(serializers.ModelSerializer):
    student = UserShortSerializer(read_only=True)
    assigned_staff = UserShortSerializer(read_only=True)
    ai_analysis = IncidentAIAnalysisSerializer(read_only=True)

    class Meta:
        model = Incident
        fields = (
            'id', 'student', 'category', 'title', 'description', 
            'severity', 'image', 'video', 'location', 'anonymous', 
            'status', 'assigned_staff', 'created_at', 'ai_analysis'
        )
        read_only_fields = ('id', 'student', 'severity', 'status', 'assigned_staff', 'created_at', 'ai_analysis')

    def create(self, validated_data):
        request = self.context.get('request')
        if request and request.user and request.user.is_authenticated:
            # If student checked 'anonymous', do not associate student or just keep student but don't output it
            # The prompt says: "Fields: student, category, ..., anonymous"
            # We save student but can hide it in output or clear it based on anonymous value.
            # Storing student is useful for tracking, but setting student=None when anonymous=True is safer.
            # Let's save student if not anonymous, else set student=None.
            if not validated_data.get('anonymous', False):
                validated_data['student'] = request.user
        return super().create(validated_data)

    def to_representation(self, instance):
        repr_data = super().to_representation(instance)
        # If the incident is anonymous, mask the student details in API responses
        if repr_data.get('anonymous'):
            repr_data['student'] = None
        return repr_data
