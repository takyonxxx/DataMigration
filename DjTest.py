from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient


# python manage.py test entries
class EntryAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_create_entry(self):
        data = {
            'name': 'Türkay Biliyor',
            'subject': 'GuestBook için test konusu',
            'message': 'GuestBook için test mesajı'
        }
        response = self.client.post('/create-entry/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_get_entries(self):
        response = self.client.get('/get-entries/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_users_data(self):
        response = self.client.get('/get-users-data/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
