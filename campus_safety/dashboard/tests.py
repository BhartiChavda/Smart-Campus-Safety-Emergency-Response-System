from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model

User = get_user_model()

class DashboardAPITests(APITestCase):
    def setUp(self):
        self.student = User.objects.create_user(
            username='studentuser',
            email='student@campus.edu',
            full_name='Student User',
            role='student',
            password='Password123!'
        )
        self.admin = User.objects.create_user(
            username='adminuser',
            email='admin@campus.edu',
            full_name='Admin User',
            role='admin',
            password='Password123!'
        )
        self.analytics_url = reverse('v1:admin_analytics')

    def test_student_cannot_access_analytics(self):
        self.client.force_authenticate(user=self.student)
        response = self.client.get(self.analytics_url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_admin_access_analytics(self):
        self.client.force_authenticate(user=self.admin)
        response = self.client.get(self.analytics_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'success')
        self.assertIn('users_metrics', response.data['data'])
        self.assertIn('weekly_trend', response.data['data'])
