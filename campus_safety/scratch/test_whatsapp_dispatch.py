import os
import sys
import django

# Set up django
sys.path.append(r'd:\OdooPractice3\Smart-Campus-Safety-Emergency-Response-System\campus_safety')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_safety.settings')
django.setup()

from rest_framework.test import APIClient
from django.contrib.auth import get_user_model
from students.models import EmergencyContact

User = get_user_model()
student = User.objects.filter(username='parthgoyal2809').first()
if not student:
    student = User.objects.filter(role='student').first()

# Make sure the student has at least one emergency contact
contact, created = EmergencyContact.objects.get_or_create(
    student=student,
    phone_number='+917069871024',
    defaults={'name': 'Parth Family', 'relation': 'Parent'}
)

print(f"Verified emergency contact for {student.username}: {contact.name} ({contact.phone_number})")

client = APIClient()
client.force_authenticate(user=student)

payload = {
    "emergency_type": "Medical",
    "description": "WhatsApp dispatch verification",
    "latitude": 22.290205,
    "longitude": 70.774612,
    "address": "Rajkot"
}

print("Creating SOS alert through API...")
response = client.post('/api/v1/emergency/sos/', payload, format='json')
print("Response Status Code:", response.status_code)
print("Response Body:", response.json() if response.status_code != 204 else "")
