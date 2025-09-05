from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        
    def test_serializer_valid_data(self):
        data = {
            'input1': 5,
            'input2': 3,
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        
    def test_serializer_invalid_data(self):
        data = {
            'input1': 5,
            'input2': 3,
            'operation': 'invalid'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)

    def test_serializer_create(self):
        data = {
            'input1': 5,
            'input2': 3,
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        calculation = serializer.save()
        self.assertEqual(calculation.input1, 5)
        self.assertEqual(calculation.input2, 3)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 8)