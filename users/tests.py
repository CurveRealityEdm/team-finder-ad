from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class UserPagesTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = get_user_model().objects.create_user(
            email='user@example.com',
            password='testpass123',
            name='Test',
            surname='User',
        )

    def test_users_list_is_available(self):
        response = self.client.get(reverse('users:users_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test User')

    def test_login_works_by_email(self):
        response = self.client.post(reverse('users:login'), {
            'email': 'user@example.com',
            'password': 'testpass123',
        })
        self.assertEqual(response.status_code, 302)
