# application/tests/test_api.py

from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from customer.models import Company
from application.models import Application

class ApplicationAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')

        # Get JWT token
        response = self.client.post('/api/token/', {
            'username': 'testuser',
            'password': 'testpass'
        }, format='json')
        self.token = response.data['access']
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + self.token)

        self.company = Company.objects.create(
            name='Test Company',
            address='123 Street',
            city='Test City',
            state='Test State',
            zip_code='00000',
            country='Test Country'
        )
        self.url = '/api/applications/'

    def test_create_application(self):
        data = {
            "company": self.company.id,
            "status": "pending"  # Valid value from STATUS_CHOICES
        }
        response = self.client.post(self.url, data, format='json')
        print("Response Status:", response.status_code)
        print("Response Data:", response.data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_application_status_retrieve(self):
        application = Application.objects.create(company=self.company, status="pending")
        url = f"/api/applications/{application.id}/status/"
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], "pending")

    def test_invalid_application_create(self):
        # Missing company ID should fail
        data = {"status": "pending"}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
