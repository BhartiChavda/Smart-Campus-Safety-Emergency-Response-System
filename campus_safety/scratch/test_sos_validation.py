import os
import sys
import django

# Set up django
sys.path.append(r'd:\OdooPractice3\Smart-Campus-Safety-Emergency-Response-System\campus_safety')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_safety.settings')
django.setup()

from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

User = get_user_model()
student = User.objects.filter(username='parthgoyal2809').first()
if not student:
    student = User.objects.filter(role='student').first()

client = APIClient()
client.force_authenticate(user=student)

payload = {
    "emergency_type": "Medical",
    "description": "Test SOS with long floats",
    "latitude": 22.290205123456,
    "longitude": 70.774612123456,
    "address": "Bangalore"
}

response = client.post('/api/v1/emergency/sos/', payload, format='json')
print("Response Status Code:", response.status_code)
print("Response Body:", response.json() if response.status_code != 204 else "")
