import os
import sys
import django

# Set up django
sys.path.append(r'd:\OdooPractice3\Smart-Campus-Safety-Emergency-Response-System\campus_safety')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_safety.settings')
django.setup()

from common.services import SMSService

print("Sending test SMS...")
success = SMSService.send_sms("+917069871024", "ShieldCampus Test: Emergency Alert triggered!")
print("Send SMS status:", success)
