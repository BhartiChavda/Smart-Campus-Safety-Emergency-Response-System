import logging
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Incident
from .services import IncidentAIService

logger = logging.getLogger(__name__)

@receiver(post_save, sender=Incident)
def trigger_incident_ai_analysis(sender, instance, created, **kwargs):
    """
    Automatically calls the AI risk analysis service upon creation of a new Incident record.
    """
    if created:
        # Check if analysis already exists to prevent duplicate execution
        if not hasattr(instance, 'ai_analysis'):
            logger.info("Triggering AI risk detection for Incident #%s", instance.id)
            IncidentAIService.analyze_incident(instance)
