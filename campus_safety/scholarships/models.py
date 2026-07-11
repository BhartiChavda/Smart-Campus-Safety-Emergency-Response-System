from django.db import models

class Scholarship(models.Model):
    """
    Saves university or external financial aid/scholarship grants.
    """
    name = models.CharField(max_length=255)
    provider = models.CharField(max_length=255)
    amount = models.CharField(max_length=100)
    eligibility = models.TextField()
    deadline = models.DateField()
    description = models.TextField()
    
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['deadline'] # Show scholarships closing soon first
        indexes = [
            models.Index(fields=['is_active', 'deadline']),
        ]

    def __str__(self):
        return f"{self.name} by {self.provider} ({self.amount})"
