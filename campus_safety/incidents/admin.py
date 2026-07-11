from django.contrib import admin
from .models import Incident, IncidentAIAnalysis

class IncidentAIAnalysisInline(admin.StackedInline):
    model = IncidentAIAnalysis
    readonly_fields = ('risk_level', 'recommended_action', 'emergency_score', 'suggestions', 'raw_response', 'created_at')
    can_delete = False
    verbose_name = "AI Assessment"

class IncidentAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'severity', 'status', 'anonymous', 'student', 'assigned_staff', 'created_at')
    list_filter = ('category', 'severity', 'status', 'anonymous', 'created_at')
    search_fields = ('title', 'description', 'location', 'student__username')
    readonly_fields = ('created_at',)
    inlines = [IncidentAIAnalysisInline]
    ordering = ('-created_at',)

class IncidentAIAnalysisAdmin(admin.ModelAdmin):
    list_display = ('incident', 'risk_level', 'emergency_score', 'created_at')
    list_filter = ('risk_level', 'emergency_score')
    search_fields = ('incident__title', 'recommended_action', 'suggestions')
    readonly_fields = ('created_at',)

admin.site.register(Incident, IncidentAdmin)
admin.site.register(IncidentAIAnalysis, IncidentAIAnalysisAdmin)
