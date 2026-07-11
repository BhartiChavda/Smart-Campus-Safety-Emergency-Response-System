import os
import sys
import django

# Set up django
sys.path.append(r'd:\OdooPractice3\Smart-Campus-Safety-Emergency-Response-System\campus_safety')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_safety.settings')
django.setup()

from emergency.models import EmergencyAlert

alerts = EmergencyAlert.objects.all().order_by('-created_at')[:5]
print("Last 5 alerts:")
for a in alerts:
    print(f"ID: {a.id} | Student: {a.student.username} | Type: {a.emergency_type} | Lat: {a.latitude} | Lon: {a.longitude} | Address: {a.address} | Created: {a.created_at}")
