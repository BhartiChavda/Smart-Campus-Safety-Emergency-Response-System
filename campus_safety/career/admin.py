from django.contrib import admin
from .models import CareerGuidanceResult, ResumeReviewResult, AICounselingChat

class CareerGuidanceResultAdmin(admin.ModelAdmin):
    list_display = ('student', 'created_at')
    search_fields = ('student__username', 'academic_background', 'skills', 'interests')
    ordering = ('-created_at',)

class ResumeReviewResultAdmin(admin.ModelAdmin):
    list_display = ('student', 'score', 'created_at')
    list_filter = ('score',)
    search_fields = ('student__username', 'feedback')
    ordering = ('-created_at',)

class AICounselingChatAdmin(admin.ModelAdmin):
    list_display = ('student', 'is_from_ai', 'message_snippet', 'created_at')
    list_filter = ('is_from_ai', 'created_at')
    search_fields = ('student__username', 'message')
    ordering = ('created_at',)

    def message_snippet(self, obj):
        return obj.message[:50]
    message_snippet.short_description = "Message"

admin.site.register(CareerGuidanceResult, CareerGuidanceResultAdmin)
admin.site.register(ResumeReviewResult, ResumeReviewResultAdmin)
admin.site.register(AICounselingChat, AICounselingChatAdmin)
