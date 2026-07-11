from rest_framework import status, views, permissions
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password
from django.utils import timezone
from .serializers import (
    UserRegisterSerializer, OTPVerifySerializer, SendOTPSerializer,
    ResetPasswordSerializer, ChangePasswordSerializer, UserProfileSerializer
)
from .services import OTPService
from .constants import OTP_PURPOSE_REGISTRATION, OTP_PURPOSE_RESET

User = get_user_model()

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    Customizes JWT token payload to return core user properties alongside standard tokens.
    """
    def validate(self, attrs):
        # Default simplejwt validation checks credentials and is_active status
        data = super().validate(attrs)
        
        # Inject profile parameters into response
        data['user'] = {
            'id': self.user.id,
            'username': self.user.username,
            'email': self.user.email,
            'role': self.user.role,
            'full_name': self.user.full_name,
            'profile_image': self.user.profile_image.url if self.user.profile_image else None
        }
        return data


class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


class RegisterView(views.APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = UserRegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    'status': 'success',
                    'message': 'Registration successful. A verification OTP has been dispatched to your email.',
                    'data': serializer.data
                },
                status=status.HTTP_201_CREATED
            )
        return Response(
            {
                'status': 'error',
                'message': 'Registration failed',
                'errors': serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )


class SendOTPView(views.APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = SendOTPSerializer(data=request.data)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            purpose = serializer.validated_data['purpose']
            
            sent = OTPService.generate_and_send_otp(email, purpose)
            if sent:
                return Response({
                    'status': 'success',
                    'message': f'OTP code sent successfully to {email}.'
                }, status=status.HTTP_200_OK)
                
            return Response({
                'status': 'error',
                'message': 'Failed to send OTP email. Please try again later.'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            
        return Response({
            'status': 'error',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class VerifyOTPView(views.APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = OTPVerifySerializer(data=request.data)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            otp_code = serializer.validated_data['otp_code']
            purpose = serializer.validated_data['purpose']
            
            verified = OTPService.verify_otp_code(email, otp_code, purpose)
            if verified:
                # If verifying registration, activate user profile
                if purpose == OTP_PURPOSE_REGISTRATION:
                    user = User.objects.filter(email__iexact=email).first()
                    if user:
                        user.is_active = True
                        user.save()
                        
                return Response({
                    'status': 'success',
                    'message': 'OTP verification successful.'
                }, status=status.HTTP_200_OK)
                
            return Response({
                'status': 'error',
                'message': 'Invalid or expired OTP code.'
            }, status=status.HTTP_400_BAD_REQUEST)
            
        return Response({
            'status': 'error',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class ResetPasswordView(views.APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = ResetPasswordSerializer(data=request.data)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            otp_code = serializer.validated_data['otp_code']
            new_password = serializer.validated_data['new_password']
            
            # Double check OTP verification records (must be verified or matching)
            verified = OTPService.verify_otp_code(email, otp_code, OTP_PURPOSE_RESET)
            if not verified:
                # Fallback check if already marked verified in the last 10 minutes
                from .models import UserOTP
                from datetime import timedelta
                expiry_cutoff = timezone.now() - timedelta(minutes=10)
                already_verified = UserOTP.objects.filter(
                    email=email,
                    otp_code=otp_code,
                    purpose=OTP_PURPOSE_RESET,
                    is_verified=True,
                    created_at__gte=expiry_cutoff
                ).exists()
                if not already_verified:
                    return Response({
                        'status': 'error',
                        'message': 'OTP code has not been verified or has expired.'
                    }, status=status.HTTP_400_BAD_REQUEST)
            
            user = User.objects.filter(email__iexact=email).first()
            if user:
                user.set_password(new_password)
                user.is_active = True # safety fallback
                user.save()
                return Response({
                    'status': 'success',
                    'message': 'Your password has been successfully reset.'
                }, status=status.HTTP_200_OK)
                
            return Response({
                'status': 'error',
                'message': 'User profile not found.'
            }, status=status.HTTP_404_NOT_FOUND)
            
        return Response({
            'status': 'error',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class ChangePasswordView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data)
        if serializer.is_valid():
            user = request.user
            if not user.check_password(serializer.validated_data['old_password']):
                return Response({
                    'status': 'error',
                    'message': 'Incorrect current password.'
                }, status=status.HTTP_400_BAD_REQUEST)
                
            user.set_password(serializer.validated_data['new_password'])
            user.save()
            return Response({
                'status': 'success',
                'message': 'Password changed successfully.'
            }, status=status.HTTP_200_OK)
            
        return Response({
            'status': 'error',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class UserProfileView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        serializer = UserProfileSerializer(request.user)
        return Response({
            'status': 'success',
            'data': serializer.data
        })

    def put(self, request):
        serializer = UserProfileSerializer(request.user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'status': 'success',
                'message': 'Profile updated successfully.',
                'data': serializer.data
            })
        return Response({
            'status': 'error',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class LogoutView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data.get("refresh")
            if not refresh_token:
                return Response({
                    'status': 'error',
                    'message': 'Refresh token is required.'
                }, status=status.HTTP_400_BAD_REQUEST)
            
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({
                'status': 'success',
                'message': 'Logout successful. Token revoked.'
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                'status': 'error',
                'message': 'Failed to revoke token.',
                'errors': {'non_field_errors': [str(e)]}
            }, status=status.HTTP_400_BAD_REQUEST)


from common.permissions import IsAdminOrSecurityStaffUser

class StudentDirectoryView(views.APIView):
    permission_classes = [permissions.IsAuthenticated, IsAdminOrSecurityStaffUser]

    def get(self, request):
        students = User.objects.filter(role='student')
        serializer = UserProfileSerializer(students, many=True)
        return Response({
            'status': 'success',
            'data': serializer.data
        })


class UserManagementView(views.APIView):
    permission_classes = [permissions.IsAuthenticated, IsAdminOrSecurityStaffUser]

    def get(self, request):
        role_filter = request.query_params.get('role')
        if role_filter:
            users = User.objects.filter(role=role_filter)
        else:
            users = User.objects.all()
        serializer = UserProfileSerializer(users, many=True)
        return Response({
            'status': 'success',
            'data': serializer.data
        })

    def post(self, request):
        data = request.data.copy()
        # Ensure a default username and password if not provided
        if 'username' not in data or not data['username']:
            data['username'] = data.get('email', '').split('@')[0]
        if 'password' not in data or not data['password']:
            data['password'] = 'TempPass123!'
        if 'confirm_password' not in data or not data['confirm_password']:
            data['confirm_password'] = data['password']
            
        serializer = UserRegisterSerializer(data=data)
        if serializer.is_valid():
            user = serializer.save()
            user.is_active = True  # Admin created users are active by default
            user.save()
            return Response({
                'status': 'success',
                'message': 'User created successfully.',
                'data': UserProfileSerializer(user).data
            }, status=status.HTTP_201_CREATED)
        return Response({
            'status': 'error',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class UserManagementDetailView(views.APIView):
    permission_classes = [permissions.IsAuthenticated, IsAdminOrSecurityStaffUser]

    def put(self, request, pk):
        user = User.objects.filter(pk=pk).first()
        if not user:
            return Response({'status': 'error', 'message': 'User not found.'}, status=status.HTTP_404_NOT_FOUND)
        serializer = UserProfileSerializer(user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'status': 'success',
                'message': 'User updated successfully.',
                'data': serializer.data
            })
        return Response({
            'status': 'error',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        user = User.objects.filter(pk=pk).first()
        if not user:
            return Response({'status': 'error', 'message': 'User not found.'}, status=status.HTTP_404_NOT_FOUND)
        user.delete()
        return Response({
            'status': 'success',
            'message': 'User deleted successfully.'
        })

