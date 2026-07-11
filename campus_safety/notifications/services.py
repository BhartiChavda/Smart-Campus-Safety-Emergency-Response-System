import logging
from .models import Notification
from common.services import PushNotificationService

logger = logging.getLogger(__name__)

class NotificationService:
    @staticmethod
    def notify_user(user, title, message, notif_type, data=None):
        """
        Creates a notification instance in the database and dispatches a push notification via Firebase.
        """
        try:
            # 1. Create DB entry
            notification = Notification.objects.create(
                user=user,
                title=title,
                message=message,
                type=notif_type
            )
            
            # 2. Trigger FCM push notification simulation
            PushNotificationService.send_push_notification(
                user=user,
                title=title,
                message=message,
                data=data or {}
            )
            
            return notification
        except Exception as e:
            logger.error("Failed to notify user %s: %s", user.username, str(e))
            return None

    @staticmethod
    def notify_multiple_users(users, title, message, notif_type, data=None):
        """
        Helper to notify a group of users (e.g. all security staff, or all admins).
        """
        notifications = []
        for user in users:
            notif = NotificationService.notify_user(user, title, message, notif_type, data)
            if notif:
                notifications.append(notif)
        return notifications
