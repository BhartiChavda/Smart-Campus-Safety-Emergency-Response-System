from django.db import models

class University(models.Model):
    name = models.CharField(max_length=255, unique=True)
    state = models.CharField(max_length=100)
    city = models.CharField(max_length=100, blank=True)
    type = models.CharField(max_length=100)  # e.g., Central, State, Private, Deemed, Institute of National Importance
    established = models.IntegerField(null=True, blank=True)
    website = models.URLField(max_length=500, blank=True)
    
    class Meta:
        verbose_name_plural = "Universities"
        ordering = ['name']
        indexes = [
            models.Index(fields=['state']),
            models.Index(fields=['type']),
        ]
        
    def __str__(self):
        return f"{self.name} ({self.state})"
