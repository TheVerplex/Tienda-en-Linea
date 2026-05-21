from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import CustomUser


class UserTestCase(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.user = CustomUser.objects.create_user(
            username='existing_user',
            password='pass1234',
        )

    # --- REGISTRO ---
    def test_register_user(self):
        response = self.client.post('/api/auth/register/', {
            'username': 'newuser',
            'email': 'new@test.com',
            'password': 'newpass123',
            'password2': 'newpass123',
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['username'], 'newuser')

    def test_register_passwords_dont_match(self):
        response = self.client.post('/api/auth/register/', {
            'username': 'newuser',
            'email': 'new@test.com',
            'password': 'newpass123',
            'password2': 'diferente',
        })
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    # --- LOGIN ---
    def test_login_success(self):
        response = self.client.post('/api/auth/login/', {
            'username': 'existing_user',
            'password': 'pass1234',
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)

    def test_login_wrong_password(self):
        response = self.client.post('/api/auth/login/', {
            'username': 'existing_user',
            'password': 'wrongpass',
        })
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    # --- PERFIL ---
    def test_get_profile_authenticated(self):
        token = self.client.post('/api/auth/login/', {
            'username': 'existing_user',
            'password': 'pass1234',
        }).data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        response = self.client.get('/api/auth/profile/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['username'], 'existing_user')

    def test_get_profile_unauthenticated(self):
        response = self.client.get('/api/auth/profile/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)