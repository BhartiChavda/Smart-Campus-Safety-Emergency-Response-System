import os

# Overwrite myapp/views.py
views_py = """from django.shortcuts import render, redirect

def index(request):
    # Redirect index to login page
    return redirect('/auth/login/')

# Authentication Portal views
def login_view(request):
    return render(request, 'authentication/login.html', {'hide_navigation': True})

def register_view(request):
    return render(request, 'authentication/register.html', {'hide_navigation': True})

def forgot_password_view(request):
    return render(request, 'authentication/forgot_password.html', {'hide_navigation': True})

def otp_verification_view(request):
    return render(request, 'authentication/otp_verification.html', {'hide_navigation': True})

def reset_password_view(request):
    return render(request, 'authentication/reset_password.html', {'hide_navigation': True})

# Student Portal views
def student_dashboard(request):
    return render(request, 'student/dashboard.html')

def student_sos(request):
    return render(request, 'student/sos.html')

def student_report(request):
    return render(request, 'student/report_incident.html')

def student_location(request):
    return render(request, 'student/live_location.html')

def student_contacts(request):
    return render(request, 'student/emergency_contacts.html')

def student_notifications(request):
    return render(request, 'student/notifications.html')

def student_risk_detection(request):
    return render(request, 'student/ai_risk_detection.html')

def student_career_guidance(request):
    return render(request, 'student/career_guidance.html')

def student_jobs(request):
    return render(request, 'student/jobs.html')

def student_scholarships(request):
    return render(request, 'student/scholarships.html')

def student_profile(request):
    return render(request, 'student/profile.html')

def student_settings(request):
    return render(request, 'student/settings.html')

# Security Portal views
def security_dashboard(request):
    return render(request, 'security/dashboard.html')

def security_requests(request):
    return render(request, 'security/emergency_requests.html')

def security_reports(request):
    return render(request, 'security/incident_reports.html')

def security_tracking(request):
    return render(request, 'security/live_tracking.html')

def security_notifications(request):
    return render(request, 'security/notifications.html')

def security_students(request):
    return render(request, 'security/students.html')

def security_analytics(request):
    return render(request, 'security/analytics.html')

def security_profile(request):
    return render(request, 'security/profile.html')

def security_settings(request):
    return render(request, 'security/settings.html')

# Admin Portal views
def admin_dashboard(request):
    return render(request, 'admin_panel/dashboard.html')

def admin_users(request):
    return render(request, 'admin_panel/users.html')

def admin_students(request):
    return render(request, 'admin_panel/students.html')

def admin_security_staff(request):
    return render(request, 'admin_panel/security_staff.html')

def admin_incidents(request):
    return render(request, 'admin_panel/incidents.html')

def admin_emergency_alerts(request):
    return render(request, 'admin_panel/emergency_alerts.html')

def admin_careers(request):
    return render(request, 'admin_panel/careers.html')

def admin_scholarships(request):
    return render(request, 'admin_panel/scholarships.html')

def admin_reports(request):
    return render(request, 'admin_panel/reports.html')

def admin_analytics(request):
    return render(request, 'admin_panel/analytics.html')

def admin_profile(request):
    return render(request, 'admin_panel/profile.html')

def admin_settings(request):
    return render(request, 'admin_panel/settings.html')
"""

with open('myapp/views.py', 'w', encoding='utf-8') as f:
    f.write(views_py)

# Create myapp/urls.py
urls_py = """from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    
    # Auth
    path('auth/login/', views.login_view, name='login'),
    path('auth/register/', views.register_view, name='register'),
    path('auth/forgot-password/', views.forgot_password_view, name='forgot_password'),
    path('auth/otp/', views.otp_verification_view, name='otp_verification'),
    path('auth/reset-password/', views.reset_password_view, name='reset_password'),
    
    # Student
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
    path('student/sos/', views.student_sos, name='student_sos'),
    path('student/report/', views.student_report, name='student_report'),
    path('student/location/', views.student_location, name='student_location'),
    path('student/contacts/', views.student_contacts, name='student_contacts'),
    path('student/notifications/', views.student_notifications, name='student_notifications'),
    path('student/risk-detection/', views.student_risk_detection, name='student_risk_detection'),
    path('student/career-guidance/', views.student_career_guidance, name='student_career_guidance'),
    path('student/jobs/', views.student_jobs, name='student_jobs'),
    path('student/scholarships/', views.student_scholarships, name='student_scholarships'),
    path('student/profile/', views.student_profile, name='student_profile'),
    path('student/settings/', views.student_settings, name='student_settings'),
    
    # Security
    path('security/dashboard/', views.security_dashboard, name='security_dashboard'),
    path('security/requests/', views.security_requests, name='security_requests'),
    path('security/reports/', views.security_reports, name='security_reports'),
    path('security/tracking/', views.security_tracking, name='security_tracking'),
    path('security/notifications/', views.security_notifications, name='security_notifications'),
    path('security/students/', views.security_students, name='security_students'),
    path('security/analytics/', views.security_analytics, name='security_analytics'),
    path('security/profile/', views.security_profile, name='security_profile'),
    path('security/settings/', views.security_settings, name='security_settings'),
    
    # Admin
    path('admin-panel/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-panel/users/', views.admin_users, name='admin_users'),
    path('admin-panel/students/', views.admin_students, name='admin_students'),
    path('admin-panel/security-staff/', views.admin_security_staff, name='admin_security_staff'),
    path('admin-panel/incidents/', views.admin_incidents, name='admin_incidents'),
    path('admin-panel/emergency-alerts/', views.admin_emergency_alerts, name='admin_emergency_alerts'),
    path('admin-panel/careers/', views.admin_careers, name='admin_careers'),
    path('admin-panel/scholarships/', views.admin_scholarships, name='admin_scholarships'),
    path('admin-panel/reports/', views.admin_reports, name='admin_reports'),
    path('admin-panel/analytics/', views.admin_analytics, name='admin_analytics'),
    path('admin-panel/profile/', views.admin_profile, name='admin_profile'),
    path('admin-panel/settings/', views.admin_settings, name='admin_settings'),
]
"""

with open('myapp/urls.py', 'w', encoding='utf-8') as f:
    f.write(urls_py)

print("Views and app routing configured.")
