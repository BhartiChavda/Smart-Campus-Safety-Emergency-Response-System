from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from .models import Notification
from .constants import NOTIF_TYPE_SYSTEM

User = get_user_model()

class NotificationAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='notifuser',
            email='notif@campus.edu',
            full_name='Notif User',
            role='student',
            password='Password123!'
        )
        self.notification = Notification.objects.create(
            user=self.user,
            title='Test Title',
            message='Test message content',
            type=NOTIF_TYPE_SYSTEM
        )
        self.list_url = reverse('v1:notification-list')
        self.mark_read_url = reverse('v1:notification-mark-read', kwargs={'pk': self.notification.pk})
        
        # Authenticate
        self.client.force_authenticate(user=self.user)

    def test_list_notifications(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Standard pagination structure
        self.assertIn('results', response.data)
        self.assertEqual(len(response.data['results']), 1)

    def test_mark_notification_read(self):
        response = self.client.post(self.mark_read_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.notification.refresh_from_db()
        self.assertTrue(self.notification.read_status)
