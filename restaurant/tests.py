from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from rest_framework.authtoken.models import Token

from .models import MenuItem, Booking


class MenuItemTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='tester', password='StrongPass123')
        self.token = Token.objects.create(user=self.user)
        self.menu_item = MenuItem.objects.create(title='Greek Salad', price=12.99, featured=True)

    def test_list_menu_items_no_auth_required(self):
        """Anyone should be able to GET the menu list without logging in."""
        response = self.client.get('/api/menu/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_menu_item_requires_auth(self):
        """Creating a menu item without a token should be rejected."""
        payload = {'title': 'Lemon Dessert', 'price': '5.50', 'featured': False}
        response = self.client.post('/api/menu/', payload)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_menu_item_with_auth(self):
        """An authenticated user (with token) can add a new menu item."""
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        payload = {'title': 'Lemon Dessert', 'price': '5.50', 'featured': False}
        response = self.client.post('/api/menu/', payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(MenuItem.objects.count(), 2)

    def test_retrieve_single_menu_item(self):
        response = self.client.get(f'/api/menu/{self.menu_item.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Greek Salad')


class BookingTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='diner', password='StrongPass123')
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)

    def test_create_booking(self):
        payload = {
            'name': 'Ayan Khan',
            'no_of_guests': 4,
            'booking_date': '2026-07-01T19:30:00Z',
        }
        response = self.client.post('/api/bookings/', payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 1)

    def test_booking_requires_auth(self):
        self.client.credentials()  # clear token
        response = self.client.post('/api/bookings/', {
            'name': 'Walk-in',
            'no_of_guests': 2,
            'booking_date': '2026-07-01T19:30:00Z',
        })
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_list_bookings(self):
        Booking.objects.create(name='Existing Guest', no_of_guests=2, booking_date='2026-07-02T20:00:00Z')
        response = self.client.get('/api/bookings/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']) if 'results' in response.data else len(response.data), 1)


class UserRegistrationTests(APITestCase):
    def test_register_new_user_via_djoser(self):
        payload = {
            'username': 'newuser',
            'password': 'StrongPass123',
            're_password': 'StrongPass123',
            'email': 'newuser@example.com',
        }
        response = self.client.post('/auth/users/', payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username='newuser').exists())

    def test_obtain_token_after_registration(self):
        User.objects.create_user(username='loginuser', password='StrongPass123')
        response = self.client.post('/auth/token/login/', {
            'username': 'loginuser',
            'password': 'StrongPass123',
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('auth_token', response.data)
