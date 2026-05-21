from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from users.models import CustomUser
from products.models import Product
from .models import Cart, CartItem


class CartTestCase(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.user = CustomUser.objects.create_user(
            username='user_test',
            password='user1234',
            role='user'
        )
        self.product = Product.objects.create(
            name='Teclado',
            price=49.99,
            stock=20,
        )
        token = self.client.post('/api/auth/login/', {
            'username': 'user_test',
            'password': 'user1234',
        }).data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

    # --- VER CARRITO ---
    def test_get_cart(self):
        response = self.client.get('/api/cart/me/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    # --- AGREGAR ITEM ---
    def test_add_item_to_cart(self):
        response = self.client.post('/api/cart/add/', {
            'product_id': self.product.id,
            'quantity': 2,
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['items']), 1)

    def test_add_item_product_not_found(self):
        response = self.client.post('/api/cart/add/', {
            'product_id': 9999,
            'quantity': 1,
        })
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_add_item_insufficient_stock(self):
        response = self.client.post('/api/cart/add/', {
            'product_id': self.product.id,
            'quantity': 9999,
        })
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    # --- MODIFICAR ITEM ---
    def test_update_cart_item(self):
        self.client.post('/api/cart/add/', {
            'product_id': self.product.id,
            'quantity': 1,
        })
        cart = Cart.objects.get(user=self.user)
        item = cart.items.first()
        response = self.client.patch(f'/api/cart/update/{item.id}/', {
            'quantity': 3,
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    # --- ELIMINAR ITEM ---
    def test_remove_cart_item(self):
        self.client.post('/api/cart/add/', {
            'product_id': self.product.id,
            'quantity': 1,
        })
        cart = Cart.objects.get(user=self.user)
        item = cart.items.first()
        response = self.client.delete(f'/api/cart/remove/{item.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['items']), 0)