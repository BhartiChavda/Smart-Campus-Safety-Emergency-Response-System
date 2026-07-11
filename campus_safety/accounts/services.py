import random
from datetime import timedelta
from django.utils import timezone
from .models import UserOTP
from common.services import EmailService

class OTPService:
    @staticmethod
    def generate_and_send_otp(email, purpose):
        """
        Generates a 6-digit numeric OTP, saves it to the database, and dispatches it via SMTP email.
        """
        # Generate a random 6-digit code
        otp_code = f"{random.randint(100000, 999999)}"
        
        # Invalidate old OTPs for this purpose
        UserOTP.objects.filter(email=email, purpose=purpose, is_verified=False).delete()
        
        # Save to database
        UserOTP.objects.create(email=email, otp_code=otp_code, purpose=purpose)
        
        # Dispatch SMTP mail
        return EmailService.send_otp_email(email, otp_code)

    @staticmethod
    def verify_otp_code(email, otp_code, purpose):
        """
        Validates the OTP code. Check if it matches, is unverified, and is less than 10 minutes old.
        """
        expiry_cutoff = timezone.now() - timedelta(minutes=10)
        
        otp_record = UserOTP.objects.filter(
            email=email,
            otp_code=otp_code,
            purpose=purpose,
            is_verified=False,
            created_at__gte=expiry_cutoff
        ).first()
        
        if otp_record:
            otp_record.is_verified = True
            otp_record.save()
            return True
            
        return False
