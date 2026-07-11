from django.urls import path, include

app_name = 'api'

urlpatterns = [
    path('auth/', include('accounts.urls')),
    path('notifications/', include('notifications.urls')),
    path('emergency/', include('emergency.urls')),
    path('incidents/', include('incidents.urls')),
    path('career/', include('career.urls')),
    path('jobs/', include('jobs.urls')),
    path('scholarships/', include('scholarships.urls')),
    path('students/', include('students.urls')),
    path('security/', include('security.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('universities/', include('universities.urls')),
]
