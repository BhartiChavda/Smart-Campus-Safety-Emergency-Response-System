from django.contrib import admin
from .models import EmergencyContact

class EmergencyContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'relation', 'phone_number', 'email', 'student')
    list_filter = ('relation',)
    search_fields = ('name', 'phone_number', 'email', 'student__username')
    ordering = ('student', 'name')

admin.site.register(EmergencyContact, EmergencyContactAdmin)
