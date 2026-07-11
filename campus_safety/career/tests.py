from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from .models import CareerGuidanceResult, ResumeReviewResult, AICounselingChat

User = get_user_model()

class CareerAPITests(APITestCase):
    def setUp(self):
        self.student = User.objects.create_user(
            username='counselstudent',
            email='counsel@campus.edu',
            full_name='Counsel Student',
            role='student',
            password='Password123!'
        )
        self.guidance_url = reverse('v1:career_guidance')
        self.resume_url = reverse('v1:resume_review')
        self.roadmap_url = reverse('v1:learning_roadmap')
        self.chat_url = reverse('v1:ai_chat')
        
        self.client.force_authenticate(user=self.student)

    def test_request_career_guidance(self):
        payload = {
            'academic_background': 'B.Tech Computer Science Engineering',
            'skills': 'Python, JavaScript, SQL',
            'interests': 'Web Development, Artificial Intelligence'
        }
        response = self.client.post(self.guidance_url, payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(CareerGuidanceResult.objects.count(), 1)
        self.assertIn('recommendations', response.data['data'])

    def test_resume_review_upload(self):
        # Create a mock PDF file
        resume_file = SimpleUploadedFile("my_resume.pdf", b"pdf_binary_content", content_type="application/pdf")
        response = self.client.post(self.resume_url, {'resume_file': resume_file}, format='multipart')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(ResumeReviewResult.objects.count(), 1)
        self.assertGreaterEqual(response.data['data']['score'], 1)

    def test_generate_roadmap(self):
        payload = {'target_role': 'DevOps Engineer'}
        response = self.client.post(self.roadmap_url, payload)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['data']['target_role'], 'DevOps Engineer')

    def test_counseling_chat(self):
        payload = {'message': 'How can I learn React and Node?'}
        response = self.client.post(self.chat_url, payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        # Should record 2 messages in db: 1 from user, 1 from AI
        self.assertEqual(AICounselingChat.objects.count(), 2)
        self.assertIn('reply', response.data)
