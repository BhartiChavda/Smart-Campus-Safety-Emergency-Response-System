from django.contrib import admin
from .models import EmergencyAlert, UserLocation

class EmergencyAlertAdmin(admin.ModelAdmin):
    list_display = ('student', 'emergency_type', 'status', 'assigned_staff', 'created_at', 'updated_at')
    list_filter = ('emergency_type', 'status', 'created_at')
    search_fields = ('student__username', 'description', 'address')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)

class UserLocationAdmin(admin.ModelAdmin):
    list_display = ('user', 'latitude', 'longitude', 'accuracy', 'timestamp')
    list_filter = ('user__role', 'timestamp')
    search_fields = ('user__username',)
    readonly_fields = ('timestamp',)
    ordering = ('-timestamp',)

admin.site.register(EmergencyAlert, EmergencyAlertAdmin)
admin.site.register(UserLocation, UserLocationAdmin)
