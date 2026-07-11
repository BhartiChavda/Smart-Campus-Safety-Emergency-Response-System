from django.shortcuts import render, redirect

def index(request):
    # Redirect index to login page
    return redirect('/auth/login/')

# Authentication Portal views
def login_view(request):
    return render(request, 'authentication/login.html', {'hide_navigation': True})

def admin_login_view(request):
    return render(request, 'authentication/admin_login.html', {'hide_navigation': True})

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

def admin_add_career(request):
    return render(request, 'admin_panel/add_career.html')

def admin_add_scholarship(request):
    return render(request, 'admin_panel/add_scholarship.html')

def student_universities(request):
    return render(request, 'student/universities.html')

def admin_universities(request):
    return render(request, 'admin_panel/universities.html')

