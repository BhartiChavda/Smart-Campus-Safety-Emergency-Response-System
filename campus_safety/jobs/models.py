from django.db import models

JOB_TYPES = (
    ('Full-time', 'Full-time'),
    ('Part-time', 'Part-time'),
    ('Internship', 'Internship'),
    ('Contract', 'Contract'),
)

class Job(models.Model):
    """
    Saves campus recruitment or external career opportunities.
    """
    title = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    description = models.TextField()
    requirements = models.TextField()
    salary = models.CharField(max_length=100, blank=True)
    experience_level = models.CharField(max_length=100, blank=True)
    type = models.CharField(max_length=50, choices=JOB_TYPES, default='Full-time')
    
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['is_active', 'created_at']),
            models.Index(fields=['type']),
        ]

    def __str__(self):
        return f"{self.title} at {self.company} ({self.type})"
