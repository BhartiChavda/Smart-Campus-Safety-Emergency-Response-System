from django.contrib import admin
from .models import Scholarship

class ScholarshipAdmin(admin.ModelAdmin):
    list_display = ('name', 'provider', 'amount', 'deadline', 'is_active', 'created_at')
    list_filter = ('is_active', 'deadline')
    search_fields = ('name', 'provider', 'description', 'eligibility')
    ordering = ('deadline',)

admin.site.register(Scholarship, ScholarshipAdmin)
