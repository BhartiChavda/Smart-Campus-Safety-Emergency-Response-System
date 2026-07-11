from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from .models import UserOTP
from .constants import OTP_PURPOSE_REGISTRATION

User = get_user_model()

class AccountsAPITests(APITestCase):
    def setUp(self):
        self.register_url = reverse('v1:auth_register')
        self.login_url = reverse('v1:auth_login')
        self.verify_otp_url = reverse('v1:auth_verify_otp')
        self.profile_url = reverse('v1:auth_profile')
        
        self.user_data = {
            'username': 'teststudent',
            'email': 'teststudent@campus.edu',
            'full_name': 'Test Student',
            'role': 'student',
            'password': 'StrongPassword123!',
            'confirm_password': 'StrongPassword123!',
            'phone_number': '+1234567890'
        }

    def test_registration_and_otp_activation_flow(self):
        # 1. Register user
        response = self.client.post(self.register_url, self.user_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['status'], 'success')
        
        # Verify user is created but is inactive
        user = User.objects.get(username='teststudent')
        self.assertFalse(user.is_active)
        
        # Verify OTP record is generated
        otp_record = UserOTP.objects.filter(email=self.user_data['email'], purpose=OTP_PURPOSE_REGISTRATION).first()
        self.assertIsNotNone(otp_record)
        self.assertEqual(len(otp_record.otp_code), 6)
        
        # 2. Verify OTP code to activate account
        otp_payload = {
            'email': self.user_data['email'],
            'otp_code': otp_record.otp_code,
            'purpose': OTP_PURPOSE_REGISTRATION
        }
        otp_response = self.client.post(self.verify_otp_url, otp_payload)
        self.assertEqual(otp_response.status_code, status.HTTP_200_OK)
        
        # Verify user is now active
        user.refresh_from_db()
        self.assertTrue(user.is_active)
        
        # 3. Log in with JWT
        login_payload = {
            'username': self.user_data['username'],
            'password': self.user_data['password']
        }
        login_response = self.client.post(self.login_url, login_payload)
        self.assertEqual(login_response.status_code, status.HTTP_200_OK)
        self.assertIn('access', login_response.data)
        self.assertIn('refresh', login_response.data)
        
        # 4. Check profile details
        access_token = login_response.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {access_token}')
        profile_response = self.client.get(self.profile_url)
        self.assertEqual(profile_response.status_code, status.HTTP_200_OK)
        self.assertEqual(profile_response.data['data']['full_name'], 'Test Student')
