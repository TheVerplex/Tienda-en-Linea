from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from users.models import CustomUser
from .models import Product


class ProductTestCase(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.admin = CustomUser.objects.create_user(
            username='admin_test',
            password='admin1234',
            role='admin'
        )
        self.user = CustomUser.objects.create_user(
            username='user_test',
            password='user1234',
            role='user'
        )
        self.product = Product.objects.create(
            name='Laptop',
            description='Laptop de prueba',
            price=999.99,
            stock=10,
        )

    def get_token(self, username, password):
        response = self.client.post('/api/auth/login/', {
            'username': username,
            'password': password,
        })
        return response.data['access']

    def auth_admin(self):
        token = self.get_token('admin_test', 'admin1234')
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

    def auth_user(self):
        token = self.get_token('user_test', 'user1234')
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

    # --- LIST ---
    def test_list_products_authenticated(self):
        self.auth_user()
        response = self.client.get('/api/products/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_list_products_unauthenticated(self):
        response = self.client.get('/api/products/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    # --- CREATE ---
    def test_create_product_as_admin(self):
        self.auth_admin()
        response = self.client.post('/api/products/', {
            'name': 'Mouse',
            'description': 'Mouse inalambrico',
            'price': '29.99',
            'stock': 50,
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_create_product_as_user_forbidden(self):
        self.auth_user()
        response = self.client.post('/api/products/', {
            'name': 'Mouse',
            'price': '29.99',
            'stock': 5,
        })
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    # --- RETRIEVE ---
    def test_get_product_detail(self):
        self.auth_user()
        response = self.client.get(f'/api/products/{self.product.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Laptop')

    # --- UPDATE ---
    def test_update_product_as_admin(self):
        self.auth_admin()
        response = self.client.patch(f'/api/products/{self.product.id}/', {
            'price': '899.99'
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(str(response.data['price']), '899.99')

    # --- DELETE ---
    def test_delete_product_as_admin(self):
        self.auth_admin()
        response = self.client.delete(f'/api/products/{self.product.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_delete_product_as_user_forbidden(self):
        self.auth_user()
        response = self.client.delete(f'/api/products/{self.product.id}/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)