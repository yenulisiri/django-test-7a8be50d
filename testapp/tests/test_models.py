from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(
            input1=5,
            input2=3,
            operation='add'
        )
        self.assertEqual(calculation.input1, 5)
        self.assertEqual(calculation.input2, 3)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 8)


    def test_model_validation(self):
        calculation = Calculation(input1=5, input2=3, operation='invalid')
        with self.assertRaises(ValueError):
            calculation.calculate()

    def test_model_methods(self):
        calculation = Calculation(input1=5, input2=3, operation='add')
        calculation.calculate()
        self.assertEqual(calculation.result, 8)
        self.assertIsNone(calculation.error)

        calculation = Calculation(input1=5, input2=0, operation='divide')
        calculation.calculate()
        self.assertIsNone(calculation.result)
        self.assertEqual(calculation.error, "Cannot divide by zero.")

        calculation = Calculation(input1=5, input2=3, operation='subtract')
        calculation.calculate()
        self.assertEqual(calculation.result, 2)
        self.assertIsNone(calculation.error)

        calculation = Calculation(input1=5, input2=3, operation='multiply')
        calculation.calculate()
        self.assertEqual(calculation.result, 15)
        self.assertIsNone(calculation.error)

    def test_model_str_method(self):
        calculation = Calculation(input1=5, input2=3, operation='add')
        calculation.calculate()
        self.assertEqual(str(calculation), "5.0000000000 add 3.0000000000 = 8.0000000000")

        calculation = Calculation(input1=5, input2=0, operation='divide')
        calculation.calculate()
        self.assertEqual(str(calculation), "5.0000000000 divide 0.0000000000 = Error")