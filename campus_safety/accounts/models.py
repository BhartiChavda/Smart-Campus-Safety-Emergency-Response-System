from django.db import models
from django.contrib.auth.models import AbstractUser
from common.validators import validate_phone_number, validate_file_upload
from .constants import ROLE_CHOICES, ROLE_STUDENT, BLOOD_GROUPS, OTP_PURPOSE_CHOICES

class User(AbstractUser):
    """
    Custom user model supporting multi-role configuration (Admin, Student, Security Staff).
    """
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=255)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ROLE_STUDENT)
    phone_number = models.CharField(max_length=20, validators=[validate_phone_number], blank=True)
    
    # Student specific fields
    university = models.ForeignKey('universities.University', on_delete=models.SET_NULL, null=True, blank=True, related_name='students')
    department = models.CharField(max_length=100, blank=True)
    academic_year = models.CharField(max_length=50, blank=True)
    blood_group = models.CharField(max_length=5, choices=BLOOD_GROUPS, blank=True)
    medical_notes = models.TextField(blank=True)
    emergency_contact = models.CharField(max_length=255, blank=True)

    # Security specific fields
    shift = models.CharField(max_length=100, blank=True)
    zone = models.CharField(max_length=100, blank=True)
    supervisor = models.CharField(max_length=100, blank=True)
    radio = models.CharField(max_length=50, blank=True)
    
    # Generic info
    profile_image = models.ImageField(upload_to='profiles/', validators=[validate_file_upload], null=True, blank=True)
    address = models.TextField(blank=True)

    REQUIRED_FIELDS = ['email', 'full_name', 'role']

    class Meta:
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['role']),
        ]

    def __str__(self):
        return f"{self.full_name} ({self.get_role_display()})"


class UserOTP(models.Model):
    """
    Stores OTP verification codes sent to users during register or reset operations.
    """
    email = models.EmailField()
    otp_code = models.CharField(max_length=6)
    purpose = models.CharField(max_length=20, choices=OTP_PURPOSE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    is_verified = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['email', 'otp_code']),
        ]

    def __str__(self):
        return f"OTP for {self.email} ({self.purpose}) - Verified: {self.is_verified}"
