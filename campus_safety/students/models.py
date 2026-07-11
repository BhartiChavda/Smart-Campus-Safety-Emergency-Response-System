from django.db import models
from django.conf import settings
from common.validators import validate_phone_number

class EmergencyContact(models.Model):
    """
    Saves personal emergency contacts for students. Maximum of 5 contacts per student.
    """
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='emergency_contacts'
    )
    name = models.CharField(max_length=255)
    relation = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20, validators=[validate_phone_number])
    email = models.EmailField(blank=True, default='')

    class Meta:
        ordering = ['id']
        unique_together = ('student', 'phone_number')

    def __str__(self):
        return f"{self.name} ({self.relation}) for {self.student.username}"
