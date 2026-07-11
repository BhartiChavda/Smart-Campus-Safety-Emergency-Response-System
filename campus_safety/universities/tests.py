from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase
from unittest.mock import patch
from .models import University

User = get_user_model()

class UniversityTests(APITestCase):
    def setUp(self):
        # Create a test university
        self.university = University.objects.create(
            name="Test University of Technology",
            state="Maharashtra",
            city="Mumbai",
            type="Central University",
            established=1990,
            website="https://www.testuni.edu"
        )
        
        # Create users
        self.student = User.objects.create_user(
            username="student_test",
            email="student@test.edu",
            password="testpassword123",
            role="student"
        )
        self.admin = User.objects.create_user(
            username="admin_test",
            email="admin@test.edu",
            password="testpassword123",
            role="admin",
            is_staff=True,
            is_superuser=True
        )

    def test_get_universities_anonymous_unauthorized(self):
        # Anonymous users should not be allowed
        url = reverse('api:university-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_universities_authenticated_student(self):
        # Authenticated student should be allowed to read
        self.client.force_authenticate(user=self.student)
        url = reverse('api:university-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        results = response.data.get('results', response.data) if isinstance(response.data, dict) else response.data
        names = [uni['name'] for uni in results]
        self.assertIn("Test University of Technology", names)

    def test_student_cannot_create_university(self):
        # Students should not have write access
        self.client.force_authenticate(user=self.student)
        url = reverse('api:university-list')
        data = {
            "name": "Unauthorized Uni",
            "state": "Gujarat",
            "type": "State University"
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_admin_can_create_university(self):
        # Admins should have write access
        self.client.force_authenticate(user=self.admin)
        url = reverse('api:university-list')
        data = {
            "name": "Authorized Central Uni",
            "state": "Delhi",
            "city": "New Delhi",
            "type": "Central University",
            "established": 2005,
            "website": "https://www.authcentral.edu"
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(University.objects.filter(name="Authorized Central Uni").exists())

    @patch('django.core.management.call_command')
    def test_admin_can_trigger_sync_kaggle(self, mock_call_command):
        # Admins should be able to trigger sync-kaggle
        self.client.force_authenticate(user=self.admin)
        url = reverse('api:university-sync-kaggle')
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(mock_call_command.called)

    def test_student_cannot_trigger_sync_kaggle(self):
        # Students should not be able to trigger sync-kaggle
        self.client.force_authenticate(user=self.student)
        url = reverse('api:university-sync-kaggle')
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
