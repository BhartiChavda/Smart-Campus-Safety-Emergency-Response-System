import logging
from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
import requests

logger = logging.getLogger(__name__)

class EmailService:
    @staticmethod
    def send_otp_email(to_email, otp_code):
        """
        Sends the OTP verification email using Django SMTP.
        """
        subject = 'ShieldCampus - Verify Your Account OTP'
        
        # Design the OTP verification mail with rich HTML
        html_message = f"""
        <html>
        <body style="font-family: Arial, sans-serif; margin: 0; padding: 20px; background-color: #f4f5f7;">
            <div style="max-width: 600px; margin: 0 auto; background-color: #ffffff; border-radius: 12px; padding: 30px; box-shadow: 0 4px 12px rgba(0,0,0,0.05); border: 1px solid #e1e4e8;">
                <div style="text-align: center; margin-bottom: 20px;">
                    <div style="display: inline-block; width: 50px; height: 50px; background: linear-gradient(135deg, #2563eb, #4f46e5); border-radius: 10px; line-height: 50px; color: #ffffff; font-size: 24px; font-weight: bold; text-align: center; vertical-align: middle;">
                        S
                    </div>
                    <h2 style="color: #1e293b; margin-top: 10px; font-weight: 800;">ShieldCampus</h2>
                    <p style="color: #64748b; font-size: 14px; margin-top: -5px;">Campus Safety & Emergency Response</p>
                </div>
                <hr style="border: 0; border-top: 1px solid #f1f5f9; margin-bottom: 20px;">
                <p style="color: #334155; font-size: 16px; line-height: 1.6;">Hello,</p>
                <p style="color: #334155; font-size: 16px; line-height: 1.6;">Thank you for registering or requesting a verification code with ShieldCampus. Use the code below to complete your registration or password reset:</p>
                
                <div style="text-align: center; margin: 30px 0;">
                    <span style="display: inline-block; padding: 12px 30px; background-color: #eff6ff; border: 2px dashed #2563eb; color: #2563eb; font-size: 32px; font-weight: 800; tracking-spacing: 5px; border-radius: 8px;">
                        {otp_code}
                    </span>
                </div>
                
                <p style="color: #e11d48; font-size: 13px; font-weight: 600; text-align: center; margin-top: 10px;">This OTP is valid for 10 minutes. Do not share this code with anyone.</p>
                
                <hr style="border: 0; border-top: 1px solid #f1f5f9; margin-top: 30px; margin-bottom: 20px;">
                <p style="color: #64748b; font-size: 12px; line-height: 1.5; text-align: center;">
                    If you did not make this request, please ignore this email or contact safety support immediately.<br>
                    &copy; 2026 ShieldCampus Security, Inc.
                </p>
            </div>
        </body>
        </html>
        """
        
        plain_message = f"Your ShieldCampus verification code is: {otp_code}. It is valid for 10 minutes."
        
        try:
            send_mail(
                subject=subject,
                message=plain_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[to_email],
                html_message=html_message,
                fail_silently=False,
            )
            logger.info("OTP verification email sent successfully to %s", to_email)
            return True
        except Exception as e:
            logger.error("Failed to send OTP email to %s: %s", to_email, str(e))
            return False

    @staticmethod
    def send_alert_email(to_email, subject, alert_content):
        """
        Sends general alerts to emergency contacts or admins.
        """
        try:
            send_mail(
                subject=subject,
                message=alert_content,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[to_email],
                fail_silently=False
            )
            logger.info("Alert email sent successfully to %s", to_email)
            return True
        except Exception as e:
            logger.error("Failed to send alert email to %s: %s", to_email, str(e))
            return False


class SMSService:
    @staticmethod
    def send_sms(phone_number, message):
        """
        Routes SMS alerts through the Fast2SMS Gateway API.
        """
        log_msg = f"[SMS LOG] To: {phone_number} | Message: {message}"
        logger.info(log_msg)
        print(log_msg)
        
        # Fast2SMS API details
        url = "https://www.fast2sms.com/dev/bulkV2"
        import os
        api_key = os.environ.get('FAST2SMS_API_KEY')
        
        payload = {
            "message": message,
            "language": "english",
            "route": "q",  # 'q' for Quick SMS
            "numbers": str(phone_number)
        }
        
        headers = {
            "authorization": api_key,
            "Content-Type": "application/x-www-form-urlencoded",
            "Cache-Control": "no-cache"
        }
        
        try:
            response = requests.post(url, data=payload, headers=headers, timeout=10)
            logger.info("Fast2SMS Response: %s", response.text)
            print(f"[FAST2SMS STATUS] Code: {response.status_code} | Response: {response.text}")
            return response.status_code == 200
        except Exception as e:
            logger.error("Fast2SMS dispatch failed: %s", str(e))
            print(f"[FAST2SMS ERROR] Request failed: {str(e)}")
            return False


class WhatsAppService:
    @staticmethod
    def send_whatsapp(phone_number, message):
        """
        Routes WhatsApp alerts through a simulated WhatsApp Gateway API.
        """
        log_msg = f"[WHATSAPP LOG] To: {phone_number} | Message: {message}"
        logger.info(log_msg)
        print(log_msg)
        
        # Simulating external WhatsApp gateway (Twilio Sandbox / Ultramsg API style)
        print(f"[WHATSAPP STATUS] Sent WhatsApp notification successfully to {phone_number}")
        return True



class PushNotificationService:
    @staticmethod
    def send_push_notification(user, title, message, data=None):
        """
        Simulates sending Firebase Push Notification to the user.
        Uses project_id 'campus-safety-85419' for references.
        """
        # Since we are using standard Firebase Web, in a production setting we would send to the FCM endpoint.
        # Here we mock it by logging the push notification.
        fcm_log = f"[FCM PUSH LOG] User: {user.username} (Role: {user.role}) | Title: {title} | Message: {message} | Data: {data}"
        logger.info(fcm_log)
        print(fcm_log)
        return True
