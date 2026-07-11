from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from .models import Job

User = get_user_model()

class JobAPITests(APITestCase):
    def setUp(self):
        self.student = User.objects.create_user(
            username='studentreader',
            email='reader@campus.edu',
            full_name='Student Reader',
            role='student',
            password='Password123!'
        )
        self.admin = User.objects.create_user(
            username='adminmanager',
            email='manager@campus.edu',
            full_name='Admin Manager',
            role='admin',
            password='Password123!'
        )
        self.job = Job.objects.create(
            title='Software Engineer Intern',
            company='TechCorp',
            location='Remote',
            description='Web app development in Python/Django.',
            requirements='Django, Python, SQL',
            salary='Unpaid',
            experience_level='Entry Level',
            type='Internship'
        )
        self.list_url = reverse('v1:job-list')
        self.detail_url = reverse('v1:job-detail', kwargs={'pk': self.job.pk})

    def test_student_list_jobs(self):
        self.client.force_authenticate(user=self.student)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Check standard pagination results
        self.assertIn('results', response.data)
        self.assertEqual(len(response.data['results']), 1)

    def test_student_cannot_create_job(self):
        self.client.force_authenticate(user=self.student)
        payload = {
            'title': 'New Job Post',
            'company': 'Some Company',
            'location': 'On Campus',
            'description': 'Description',
            'requirements': 'Requirements',
            'type': 'Full-time'
        }
        response = self.client.post(self.list_url, payload)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_admin_create_job(self):
        self.client.force_authenticate(user=self.admin)
        payload = {
            'title': 'Senior Engineer',
            'company': 'TechCorp',
            'location': 'Hybrid',
            'description': 'Description text',
            'requirements': 'Python, DRF, AWS',
            'type': 'Full-time'
        }
        response = self.client.post(self.list_url, payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Job.objects.count(), 2)
