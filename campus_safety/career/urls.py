from django.urls import path
from .views import CareerGuidanceView, ResumeReviewView, LearningRoadmapView, AICounselingChatView

urlpatterns = [
    path('guidance/', CareerGuidanceView.as_view(), name='career_guidance'),
    path('resume-review/', ResumeReviewView.as_view(), name='resume_review'),
    path('roadmap/', LearningRoadmapView.as_view(), name='learning_roadmap'),
    path('chat/', AICounselingChatView.as_view(), name='ai_chat'),
]
