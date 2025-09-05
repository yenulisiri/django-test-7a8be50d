from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculation_list_url = reverse('calculation-list')

    def test_get_endpoint(self):
        Calculation.objects.create(input1=5, input2=3, operation='add')
        response = self.client.get(self.calculation_list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_post_endpoint(self):
        data = {
            'input1': 5,
            'input2': 3,
            'operation': 'add'
        }
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        self.assertEqual(Calculation.objects.first().result, 8)
        self.assertEqual(response.data['result'], '8.0000000000')

    def test_post_endpoint_invalid_data(self):
        data = {
            'input1': 5,
            'input2': 3,
            'operation': 'invalid'
        }
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_get_detail_endpoint(self):
        calculation = Calculation.objects.create(input1=5, input2=3, operation='add')
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], '8.0000000000')

    def test_get_detail_endpoint_not_found(self):
        url = reverse('calculation-detail', kwargs={'pk': 999})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_put_endpoint(self):
        calculation = Calculation.objects.create(input1=5, input2=3, operation='add')
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        data = {
            'input1': 10,
            'input2': 2,
            'operation': 'multiply'
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Calculation.objects.first().result, 20)

    def test_put_endpoint_not_found(self):
        url = reverse('calculation-detail', kwargs={'pk': 999})
        data = {
            'input1': 10,
            'input2': 2,
            'operation': 'multiply'
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_endpoint(self):
        calculation = Calculation.objects.create(input1=5, input2=3, operation='add')
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_delete_endpoint_not_found(self):
        url = reverse('calculation-detail', kwargs={'pk': 999})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)