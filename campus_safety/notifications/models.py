from django.db import models
from django.conf import settings
from .constants import NOTIF_TYPE_CHOICES, NOTIF_TYPE_SYSTEM

class Notification(models.Model):
    """
    Saves campus safety, emergency alerts, and job notifications sent to specific users.
    """
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='notifications'
    )
    title = models.CharField(max_length=255)
    message = models.TextField()
    type = models.CharField(max_length=30, choices=NOTIF_TYPE_CHOICES, default=NOTIF_TYPE_SYSTEM)
    read_status = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'read_status']),
            models.Index(fields=['user', 'created_at']),
        ]

    def __str__(self):
        return f"{self.title} for {self.user.username} - Read: {self.read_status}"
