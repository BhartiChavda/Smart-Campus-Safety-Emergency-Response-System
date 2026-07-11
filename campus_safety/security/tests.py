from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from emergency.models import EmergencyAlert
from emergency.constants import TYPE_MEDICAL

User = get_user_model()

class SecurityAPITests(APITestCase):
    def setUp(self):
        self.student = User.objects.create_user(
            username='studentuser',
            email='student@campus.edu',
            full_name='Student User',
            role='student',
            password='Password123!'
        )
        self.officer = User.objects.create_user(
            username='securityofficer',
            email='officer@campus.edu',
            full_name='Officer Name',
            role='security',
            password='Password123!'
        )
        self.dashboard_url = reverse('v1:security_dashboard')
        self.metrics_url = reverse('v1:security_metrics')

    def test_student_cannot_access_security_dashboard(self):
        self.client.force_authenticate(user=self.student)
        response = self.client.get(self.dashboard_url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_officer_access_security_dashboard(self):
        self.client.force_authenticate(user=self.officer)
        
        # Raise alert
        alert = EmergencyAlert.objects.create(
            student=self.student,
            emergency_type=TYPE_MEDICAL,
            description='Test',
            latitude='12.9716',
            longitude='77.5946',
            status='Pending'
        )
        
        response = self.client.get(self.dashboard_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'success')
        # Should see 1 unassigned alert
        self.assertEqual(len(response.data['data']['unassigned_sos']), 1)

    def test_officer_metrics(self):
        self.client.force_authenticate(user=self.officer)
        response = self.client.get(self.metrics_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('safety_rating', response.data['data'])
