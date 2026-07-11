from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from .models import Incident, IncidentAIAnalysis
from .constants import CAT_FIRE, STATUS_RESOLVED, SEV_CRITICAL

User = get_user_model()

class IncidentAPITests(APITestCase):
    def setUp(self):
        self.student = User.objects.create_user(
            username='studentreporter',
            email='reporter@campus.edu',
            full_name='Student Reporter',
            role='student',
            password='Password123!'
        )
        self.officer = User.objects.create_user(
            username='safetyofficer',
            email='officer2@campus.edu',
            full_name='Safety Officer',
            role='security',
            password='Password123!'
        )
        self.list_url = reverse('v1:incident-list')
        self.client.force_authenticate(user=self.student)

    def test_incident_creation_triggers_fallback_ai_analysis(self):
        payload = {
            'category': CAT_FIRE,
            'title': 'Fire in Server Room',
            'description': 'There is a heavy smoke and fire coming out from the server room inside the library.',
            'location': 'Library 1st Floor, Room 102',
            'anonymous': False
        }
        
        response = self.client.post(self.list_url, payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Incident.objects.count(), 1)
        
        # Verify AI analysis has been triggered and saved by signals
        incident = Incident.objects.first()
        self.assertIsNotNone(incident.ai_analysis)
        
        # Verify severity updated based on keywords (fire triggers CRITICAL)
        self.assertEqual(incident.severity, SEV_CRITICAL)
        self.assertEqual(incident.ai_analysis.risk_level, SEV_CRITICAL)
        self.assertEqual(incident.ai_analysis.emergency_score, 9)

    def test_officer_resolve_incident(self):
        # Create an incident
        incident = Incident.objects.create(
            student=self.student,
            category=CAT_FIRE,
            title='Minor Sparks',
            description='Electrical sparks in room 5',
            location='Hostel A',
            anonymous=False
        )
        
        resolve_url = reverse('v1:incident-resolve-incident', kwargs={'pk': incident.pk})
        
        # 1. Try to resolve as student (should fail)
        response = self.client.post(resolve_url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        
        # 2. Resolve as officer (should succeed)
        self.client.force_authenticate(user=self.officer)
        response = self.client.post(resolve_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        incident.refresh_from_db()
        self.assertEqual(incident.status, STATUS_RESOLVED)
