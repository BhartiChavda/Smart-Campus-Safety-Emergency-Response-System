from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    RegisterView, CustomTokenObtainPairView, LogoutView, SendOTPView,
    VerifyOTPView, ResetPasswordView, ChangePasswordView, UserProfileView,
    StudentDirectoryView, UserManagementView, UserManagementDetailView
)

urlpatterns = [
    path('register/', RegisterView.as_view(), name='auth_register'),
    path('login/', CustomTokenObtainPairView.as_view(), name='auth_login'),
    path('logout/', LogoutView.as_view(), name='auth_logout'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    path('send-otp/', SendOTPView.as_view(), name='auth_send_otp'),
    path('verify-otp/', VerifyOTPView.as_view(), name='auth_verify_otp'),
    path('reset-password/', ResetPasswordView.as_view(), name='auth_reset_password'),
    path('change-password/', ChangePasswordView.as_view(), name='auth_change_password'),
    
    path('profile/', UserProfileView.as_view(), name='auth_profile'),
    path('students/', StudentDirectoryView.as_view(), name='student_directory'),
    path('users/', UserManagementView.as_view(), name='user_management'),
    path('users/<int:pk>/', UserManagementDetailView.as_view(), name='user_management_detail'),
]
