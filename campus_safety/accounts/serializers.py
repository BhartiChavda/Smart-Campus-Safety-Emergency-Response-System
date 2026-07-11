from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import transaction
from .models import UserOTP
from .constants import ROLE_CHOICES, OTP_PURPOSE_REGISTRATION, OTP_PURPOSE_RESET
from .services import OTPService
from universities.serializers import UniversitySerializer
from universities.models import University

User = get_user_model()

class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    confirm_password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = (
            'id', 'username', 'email', 'full_name', 'phone_number',
            'role', 'university', 'department', 'academic_year', 'profile_image',
            'blood_group', 'medical_notes', 'address', 'emergency_contact',
            'shift', 'zone', 'supervisor', 'radio',
            'password', 'confirm_password'
        )
        extra_kwargs = {
            'role': {'required': True},
            'full_name': {'required': True},
            'email': {'required': True},
        }

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("A user with this email address already exists.")
        return value.lower()

    def validate(self, attrs):
        if attrs.get('password') != attrs.get('confirm_password'):
            raise serializers.ValidationError({"confirm_password": "Passwords do not match."})
        return attrs

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        password = validated_data.pop('password')
        
        with transaction.atomic():
            # Create user as inactive until email is verified via OTP
            user = User(**validated_data)
            user.set_password(password)
            user.is_active = False  
            user.save()
            
            # Generate and send registration OTP
            OTPService.generate_and_send_otp(user.email, OTP_PURPOSE_REGISTRATION)
            
        return user


class OTPVerifySerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp_code = serializers.CharField(max_length=6, min_length=6)
    purpose = serializers.ChoiceField(choices=[OTP_PURPOSE_REGISTRATION, OTP_PURPOSE_RESET])


class SendOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    purpose = serializers.ChoiceField(choices=[OTP_PURPOSE_REGISTRATION, OTP_PURPOSE_RESET])

    def validate_email(self, value):
        email = value.lower()
        purpose = self.initial_data.get('purpose')
        
        # For password reset, email must exist
        if purpose == OTP_PURPOSE_RESET and not User.objects.filter(email__iexact=email).exists():
            raise serializers.ValidationError("No registered user found with this email.")
        return email


class ResetPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp_code = serializers.CharField(max_length=6, min_length=6)
    new_password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    confirm_password = serializers.CharField(write_only=True, required=True)

    def validate(self, attrs):
        if attrs.get('new_password') != attrs.get('confirm_password'):
            raise serializers.ValidationError({"confirm_password": "Passwords do not match."})
        return attrs


class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True, required=True)
    new_password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    confirm_password = serializers.CharField(write_only=True, required=True)

    def validate(self, attrs):
        if attrs.get('new_password') != attrs.get('confirm_password'):
            raise serializers.ValidationError({"confirm_password": "Passwords do not match."})
        return attrs


class UserProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(read_only=True)
    email = serializers.EmailField(read_only=True)
    role = serializers.CharField(read_only=True)
    date_joined = serializers.DateTimeField(read_only=True)
    last_login = serializers.DateTimeField(read_only=True)
    university_details = UniversitySerializer(source='university', read_only=True)
    university = serializers.PrimaryKeyRelatedField(queryset=University.objects.all(), required=False, allow_null=True)

    class Meta:
        model = User
        fields = (
            'id', 'username', 'email', 'full_name', 'phone_number',
            'role', 'university', 'university_details', 'department', 'academic_year', 'profile_image',
            'blood_group', 'medical_notes', 'address', 'emergency_contact',
            'shift', 'zone', 'supervisor', 'radio',
            'date_joined', 'last_login'
        )
