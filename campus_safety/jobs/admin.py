from django.contrib import admin
from .models import Job

class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'type', 'location', 'is_active', 'created_at')
    list_filter = ('type', 'is_active', 'created_at')
    search_fields = ('title', 'company', 'description', 'requirements')
    ordering = ('-created_at',)

admin.site.register(Job, JobAdmin)
