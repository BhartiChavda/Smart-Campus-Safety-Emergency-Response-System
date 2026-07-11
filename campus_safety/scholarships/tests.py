import datetime
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from .models import Scholarship

User = get_user_model()

class ScholarshipAPITests(APITestCase):
    def setUp(self):
        self.student = User.objects.create_user(
            username='studentaid',
            email='aid@campus.edu',
            full_name='Student Aid',
            role='student',
            password='Password123!'
        )
        self.admin = User.objects.create_user(
            username='adminmanager2',
            email='manager2@campus.edu',
            full_name='Admin Manager',
            role='admin',
            password='Password123!'
        )
        self.scholarship = Scholarship.objects.create(
            name='Merit Scholarship 2026',
            provider='Global Foundation',
            amount='$5000',
            eligibility='GPA > 3.8',
            deadline=datetime.date(2026, 12, 31),
            description='Financial aid for high performing students.'
        )
        self.list_url = reverse('v1:scholarship-list')
        self.detail_url = reverse('v1:scholarship-detail', kwargs={'pk': self.scholarship.pk})

    def test_student_list_scholarships(self):
        self.client.force_authenticate(user=self.student)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Check standard pagination results
        self.assertIn('results', response.data)
        self.assertEqual(len(response.data['results']), 1)

    def test_student_cannot_create_scholarship(self):
        self.client.force_authenticate(user=self.student)
        payload = {
            'name': 'Hackathon Grant',
            'provider': 'Tech Lab',
            'amount': '$1000',
            'eligibility': 'Enrolled students',
            'deadline': '2026-10-31',
            'description': 'Details'
        }
        response = self.client.post(self.list_url, payload)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_admin_create_scholarship(self):
        self.client.force_authenticate(user=self.admin)
        payload = {
            'name': 'Science Grant',
            'provider': 'NSF',
            'amount': '$2000',
            'eligibility': 'Major in Physics/Chemistry',
            'deadline': '2026-09-30',
            'description': 'Research support.'
        }
        response = self.client.post(self.list_url, payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Scholarship.objects.count(), 2)
