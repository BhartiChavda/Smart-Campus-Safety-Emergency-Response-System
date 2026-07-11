from rest_framework import serializers
from .models import CareerGuidanceResult, ResumeReviewResult, AICounselingChat

class CareerGuidanceResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = CareerGuidanceResult
        fields = ('id', 'academic_background', 'skills', 'interests', 'recommendations', 'skills_gap', 'learning_roadmap', 'created_at')


class ResumeReviewResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResumeReviewResult
        fields = ('id', 'resume_file', 'score', 'feedback', 'suggestions', 'created_at')


class AICounselingChatSerializer(serializers.ModelSerializer):
    class Meta:
        model = AICounselingChat
        fields = ('id', 'message', 'is_from_ai', 'created_at')


class CareerGuidanceRequestSerializer(serializers.Serializer):
    academic_background = serializers.CharField(required=True)
    skills = serializers.CharField(required=True)
    interests = serializers.CharField(required=True)


class ResumeReviewRequestSerializer(serializers.Serializer):
    resume_file = serializers.FileField(required=True)


class LearningRoadmapRequestSerializer(serializers.Serializer):
    target_role = serializers.CharField(required=True)


class AICounselingChatRequestSerializer(serializers.Serializer):
    message = serializers.CharField(required=True)
