from django.contrib import admin
from .models import Notification

class NotificationAdmin(admin.ModelAdmin):
    list_display = ('user', 'title', 'type', 'read_status', 'created_at')
    list_filter = ('type', 'read_status', 'created_at')
    search_fields = ('user__username', 'title', 'message')
    ordering = ('-created_at',)

admin.site.register(Notification, NotificationAdmin)
