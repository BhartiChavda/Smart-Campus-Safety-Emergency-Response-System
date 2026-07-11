from rest_framework import status, views, permissions
from rest_framework.response import Response
from .serializers import (
    CareerGuidanceResultSerializer, ResumeReviewResultSerializer, AICounselingChatSerializer,
    CareerGuidanceRequestSerializer, ResumeReviewRequestSerializer, LearningRoadmapRequestSerializer,
    AICounselingChatRequestSerializer
)
from .models import CareerGuidanceResult, ResumeReviewResult, AICounselingChat
from .services import CareerAIService

class CareerGuidanceView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        """
        Retrieves history of student's past career guidance results.
        """
        results = CareerGuidanceResult.objects.filter(student=request.user)
        serializer = CareerGuidanceResultSerializer(results, many=True)
        return Response({
            'status': 'success',
            'data': serializer.data
        })

    def post(self, request):
        """
        Generates new career guidance suggestions based on academic inputs.
        """
        serializer = CareerGuidanceRequestSerializer(data=request.data)
        if serializer.is_valid():
            result = CareerAIService.generate_career_guidance(
                student=request.user,
                academic_background=serializer.validated_data['academic_background'],
                skills=serializer.validated_data['skills'],
                interests=serializer.validated_data['interests']
            )
            return Response({
                'status': 'success',
                'message': 'Career recommendations generated successfully.',
                'data': CareerGuidanceResultSerializer(result).data
            }, status=status.HTTP_201_CREATED)
            
        return Response({
            'status': 'error',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class ResumeReviewView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        """
        Retrieves past resume review scores.
        """
        reviews = ResumeReviewResult.objects.filter(student=request.user)
        serializer = ResumeReviewResultSerializer(reviews, many=True)
        return Response({
            'status': 'success',
            'data': serializer.data
        })

    def post(self, request):
        """
        Submits and critiques a resume file.
        """
        serializer = ResumeReviewRequestSerializer(data=request.data)
        if serializer.is_valid():
            review = CareerAIService.review_resume(
                student=request.user,
                resume_file=serializer.validated_data['resume_file']
            )
            return Response({
                'status': 'success',
                'message': 'Resume evaluated successfully.',
                'data': ResumeReviewResultSerializer(review).data
            }, status=status.HTTP_201_CREATED)
            
        return Response({
            'status': 'error',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class LearningRoadmapView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        """
        Generates step-by-step roadmap to become a specific job role.
        """
        serializer = LearningRoadmapRequestSerializer(data=request.data)
        if serializer.is_valid():
            roadmap = CareerAIService.generate_learning_roadmap(
                student=request.user,
                target_role=serializer.validated_data['target_role']
            )
            return Response({
                'status': 'success',
                'data': roadmap
            })
            
        return Response({
            'status': 'error',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class AICounselingChatView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        """
        Retrieves the counseling conversation logs.
        """
        chats = AICounselingChat.objects.filter(student=request.user)
        serializer = AICounselingChatSerializer(chats, many=True)
        return Response({
            'status': 'success',
            'data': serializer.data
        })

    def post(self, request):
        """
        Sends a query to the AI career guide and retrieves a advice reply.
        """
        serializer = AICounselingChatRequestSerializer(data=request.data)
        if serializer.is_valid():
            reply = CareerAIService.send_chat_message(
                student=request.user,
                user_message=serializer.validated_data['message']
            )
            return Response({
                'status': 'success',
                'reply': reply
            }, status=status.HTTP_201_CREATED)
            
        return Response({
            'status': 'error',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
