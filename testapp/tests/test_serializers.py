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

    def test_calculation_serializer_valid_data(self):
        valid_data = {
            'num1': 20.0,
            'num2': 8.0,
            'operation': 'multiply',
            'result': 160.0
        }
        serializer = CalculationSerializer(data=valid_data)
        self.assertTrue(serializer.is_valid())
        saved_calculation = serializer.save()
        self.assertEqual(saved_calculation.num1, 20.0)
        self.assertEqual(saved_calculation.num2, 8.0)
        self.assertEqual(saved_calculation.operation, 'multiply')
        self.assertEqual(saved_calculation.result, 160.0)

    def test_calculation_serializer_invalid_data(self):
        invalid_data = {
            'num1': 'abc',
            'num2': 8.0,
            'operation': 'multiply',
            'result': 160.0
        }
        serializer = CalculationSerializer(data=invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num1', serializer.errors)