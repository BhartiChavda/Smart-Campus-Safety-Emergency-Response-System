import logging
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model

User = get_user_model()
logger = logging.getLogger(__name__)

@receiver(post_save, sender=User)
def handle_user_creation(sender, instance, created, **kwargs):
    """
    Signal executed immediately after a User record is saved.
    """
    if created:
        logger.info("New campus user created: %s with role: %s", instance.username, instance.role)
