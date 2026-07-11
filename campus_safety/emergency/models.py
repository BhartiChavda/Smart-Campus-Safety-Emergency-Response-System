from django.db import models
from django.conf import settings
from common.validators import validate_latitude, validate_longitude
from .constants import EMERGENCY_TYPES, ALERT_STATUS_CHOICES, STATUS_PENDING

class EmergencyAlert(models.Model):
    """
    Tracks raised student SOS emergency alerts, assigned security staff, and resolution updates.
    """
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='raised_alerts'
    )
    emergency_type = models.CharField(max_length=50, choices=EMERGENCY_TYPES)
    description = models.TextField(blank=True)
    
    # Coordinate details
    latitude = models.DecimalField(
        max_digits=9, decimal_places=6,
        validators=[validate_latitude]
    )
    longitude = models.DecimalField(
        max_digits=9, decimal_places=6,
        validators=[validate_longitude]
    )
    address = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=20, choices=ALERT_STATUS_CHOICES, default=STATUS_PENDING)
    priority = models.CharField(
        max_length=20,
        choices=[('Low', 'Low'), ('Medium', 'Medium'), ('High', 'High')],
        default='Medium'
    )
    
    assigned_staff = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='assigned_emergencies'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['student', 'status']),
            models.Index(fields=['assigned_staff']),
        ]

    def __str__(self):
        return f"{self.emergency_type} Alert by {self.student.username} ({self.status})"


class UserLocation(models.Model):
    """
    Stores historical and current tracking locations of students and security staff.
    """
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='locations'
    )
    latitude = models.DecimalField(
        max_digits=9, decimal_places=6,
        validators=[validate_latitude]
    )
    longitude = models.DecimalField(
        max_digits=9, decimal_places=6,
        validators=[validate_longitude]
    )
    accuracy = models.FloatField(null=True, blank=True)
    timestamp = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['user', 'timestamp']),
        ]

    def __str__(self):
        return f"{self.user.username} at ({self.latitude}, {self.longitude}) at {self.timestamp}"
