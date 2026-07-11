from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from .models import EmergencyContact

User = get_user_model()

class StudentsAPITests(APITestCase):
    def setUp(self):
        self.student = User.objects.create_user(
            username='studentportal',
            email='portal@campus.edu',
            full_name='Student Portal User',
            role='student',
            password='Password123!'
        )
        self.contacts_url = reverse('v1:emergency-contact-list')
        self.dashboard_url = reverse('v1:student_dashboard')
        
        self.client.force_authenticate(user=self.student)

    def test_crud_emergency_contacts(self):
        # 1. Create contact
        payload = {
            'name': 'Mom',
            'relation': 'Mother',
            'phone_number': '+1987654321',
            'email': 'mom@family.com'
        }
        response = self.client.post(self.contacts_url, payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(EmergencyContact.objects.count(), 1)
        
        # 2. Get contact list
        response = self.client.get(self.contacts_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_five_contacts_limit(self):
        # Create 5 contacts first
        for i in range(5):
            EmergencyContact.objects.create(
                student=self.student,
                name=f"Contact {i}",
                relation="Friend",
                phone_number=f"+100000000{i}",
                email=f"friend{i}@campus.edu"
            )
            
        # Try to add a 6th contact (should fail)
        payload = {
            'name': 'Extra Contact',
            'relation': 'Relative',
            'phone_number': '+1000000009',
            'email': 'extra@campus.edu'
        }
        response = self.client.post(self.contacts_url, payload)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("maximum of 5", str(response.data))

    def test_duplicate_phone_number_limit(self):
        # Create a contact first
        EmergencyContact.objects.create(
            student=self.student,
            name="John Doe",
            relation="Father",
            phone_number="+17069871024",
            email="john@father.com"
        )
        # Try to add a duplicate contact with the same phone number
        payload = {
            'name': 'Duplicate John',
            'relation': 'Dad',
            'phone_number': '+17069871024',
            'email': 'duplicate@father.com'
        }
        response = self.client.post(self.contacts_url, payload)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("already registered this phone number", str(response.data))

    def test_student_dashboard_endpoint(self):
        response = self.client.get(self.dashboard_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'success')
        self.assertIn('active_sos', response.data['data'])
        self.assertIn('profile', response.data['data'])
