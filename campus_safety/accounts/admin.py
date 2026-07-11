from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, UserOTP

class CustomUserAdmin(UserAdmin):
    """
    Enables managing custom User attributes like roles and academic years in Django admin.
    """
    list_display = ('username', 'email', 'full_name', 'role', 'department', 'is_active', 'date_joined')
    list_filter = ('role', 'is_active', 'department', 'academic_year')
    search_fields = ('username', 'email', 'full_name', 'phone_number')
    ordering = ('-date_joined',)
    
    # Define custom fieldsets for editing user details
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Campus Info', {
            'fields': (
                'role', 'phone_number', 'department', 'academic_year',
                'profile_image', 'blood_group', 'medical_notes',
                'address', 'emergency_contact'
            ),
        }),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Custom Campus Info', {
            'fields': (
                'role', 'full_name', 'email', 'phone_number', 'department', 
                'academic_year', 'blood_group', 'medical_notes', 'address', 
                'emergency_contact'
            ),
        }),
    )

class UserOTPAdmin(admin.ModelAdmin):
    list_display = ('email', 'otp_code', 'purpose', 'is_verified', 'created_at')
    list_filter = ('purpose', 'is_verified')
    search_fields = ('email', 'otp_code')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)

admin.site.register(User, CustomUserAdmin)
admin.site.register(UserOTP, UserOTPAdmin)
