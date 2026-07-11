from rest_framework import permissions

class IsNotificationOwner(permissions.BasePermission):
    """
    Ensures that users can only interact with their own notifications.
    """
    def has_object_permission(self, request, view, obj):
        return obj.user == request.user
