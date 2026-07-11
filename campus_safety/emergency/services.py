import logging
from django.contrib.auth import get_user_model
from django.db.models import Q
from .models import EmergencyAlert
from common.services import SMSService, EmailService, WhatsAppService
from notifications.services import NotificationService
from notifications.constants import NOTIF_TYPE_SOS

User = get_user_model()
logger = logging.getLogger(__name__)

class SOSDispatchService:
    @staticmethod
    def dispatch_sos_alert(alert):
        """
        Executes automated multi-channel dispatch workflows when an SOS emergency is raised:
        - Sends WhatsApp logging simulator for personal emergency contacts.
        - Dispatches safety emails to personal emergency contacts.
        - Pushes database and FCM notifications to all Admins and Security Staff.
        - Confirms with the student that assistance has been dispatched.
        """
        student = alert.student
        message = (
            f"EMERGENCY SOS ALERT! Student {student.full_name} has raised a {alert.emergency_type} emergency alert. "
            f"Coordinates: ({alert.latitude}, {alert.longitude}). Address: {alert.address or 'N/A'}. "
            f"Description: {alert.description or 'No description provided.'}"
        )
        
        # 1. Alert Student's Emergency Contacts (dynamically imported to avoid circular import issues)
        try:
            from students.models import EmergencyContact
            contacts = EmergencyContact.objects.filter(student=student)
            for contact in contacts:
                # Log simulated WhatsApp
                if contact.phone_number:
                    relation_text = f"your {contact.relation}" if contact.relation else "your contact"
                    contact_msg = (
                        f"Hello {contact.name}, {relation_text} {student.full_name} is in emergency! "
                        f"They raised a {alert.emergency_type} SOS alert at coordinates ({alert.latitude}, {alert.longitude}). "
                        f"Location: {alert.address or 'N/A'}. "
                        f"Description: {alert.description or 'No description provided.'} Please check on them."
                    )
                    WhatsAppService.send_whatsapp(
                        phone_number=contact.phone_number,
                        message=contact_msg
                    )
                # Send email alert
                if contact.email:
                    EmailService.send_alert_email(
                        to_email=contact.email,
                        subject=f"URGENT: Emergency Alert Raised for {student.full_name}",
                        alert_content=message
                    )
        except Exception as e:
            logger.error("Failed to notify personal emergency contacts: %s", str(e))
            
        # 2. Alert Admins
        admins = User.objects.filter(Q(role='admin') | Q(is_superuser=True))
        for admin in admins:
            NotificationService.notify_user(
                user=admin,
                title=f"SOS ALERT: {alert.emergency_type}",
                message=f"Student {student.full_name} has raised an alert. Address: {alert.address or 'N/A'}",
                notif_type=NOTIF_TYPE_SOS,
                data={'alert_id': alert.id, 'latitude': str(alert.latitude), 'longitude': str(alert.longitude)}
            )
            if admin.email:
                EmailService.send_alert_email(
                    to_email=admin.email,
                    subject=f"ADMIN NOTIFICATION: SOS {alert.emergency_type} Alert",
                    alert_content=message
                )
                
        # 3. Alert Security Staff
        security_staff = User.objects.filter(role='security')
        for staff in security_staff:
            NotificationService.notify_user(
                user=staff,
                title=f"SOS ALERT: {alert.emergency_type} nearby",
                message=f"Emergency near {alert.address or 'unknown location'}. Dispatch immediately.",
                notif_type=NOTIF_TYPE_SOS,
                data={'alert_id': alert.id, 'latitude': str(alert.latitude), 'longitude': str(alert.longitude)}
            )
            if staff.email:
                EmailService.send_alert_email(
                    to_email=staff.email,
                    subject=f"SECURITY DISPATCH: Active {alert.emergency_type} alert",
                    alert_content=message
                )

        # 4. Confirmation notification to the Student
        NotificationService.notify_user(
            user=student,
            title="Emergency SOS Dispatched",
            message="Your emergency SOS alert has been received. Security dispatch has been initiated. Stand by.",
            notif_type=NOTIF_TYPE_SOS,
            data={'alert_id': alert.id}
        )
        
        logger.info("SOS Emergency Alert %s dispatched successfully", alert.id)
        return True
