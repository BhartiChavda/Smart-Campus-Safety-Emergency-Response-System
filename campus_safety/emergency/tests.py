from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from .models import EmergencyAlert, UserLocation
from .constants import TYPE_MEDICAL, STATUS_PENDING, STATUS_RESOLVED

User = get_user_model()

class EmergencyAPITests(APITestCase):
    def setUp(self):
        self.student = User.objects.create_user(
            username='studentuser',
            email='student@campus.edu',
            full_name='Student User',
            role='student',
            password='Password123!'
        )
        self.security = User.objects.create_user(
            username='officeruser',
            email='officer@campus.edu',
            full_name='Officer User',
            role='security',
            password='Password123!'
        )
        self.sos_list_url = reverse('v1:emergency-alert-list')
        self.location_update_url = reverse('v1:user-location-update-location')
        self.nearby_staff_url = reverse('v1:user-location-nearby-security-staff')
        
        # Authenticate student
        self.client.force_authenticate(user=self.student)

    def test_create_sos_alert(self):
        payload = {
            'emergency_type': TYPE_MEDICAL,
            'description': 'Passed out in Chemistry Lab',
            'latitude': '12.971600',
            'longitude': '77.594600',
            'address': 'Chemistry block, Floor 2'
        }
        response = self.client.post(self.sos_list_url, payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(EmergencyAlert.objects.count(), 1)
        
        alert = EmergencyAlert.objects.first()
        self.assertEqual(alert.student, self.student)
        self.assertEqual(alert.status, STATUS_PENDING)

    def test_update_location(self):
        payload = {
            'latitude': '12.971600',
            'longitude': '77.594600',
            'accuracy': 10.0
        }
        response = self.client.post(self.location_update_url, payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(UserLocation.objects.count(), 1)

    def test_nearby_security_staff(self):
        # 1. Update security officer's location
        UserLocation.objects.create(
            user=self.security,
            latitude='12.971800',
            longitude='77.594800',
            accuracy=5.0
        )
        
        # 2. Get nearby staff from student's perspective
        response = self.client.get(self.nearby_staff_url, {'latitude': '12.971600', 'longitude': '77.594600'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['data']), 1)
        self.assertEqual(response.data['data'][0]['officer']['id'], self.security.id)
