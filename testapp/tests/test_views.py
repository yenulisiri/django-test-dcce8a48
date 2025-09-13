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
        self.calculate_url = reverse('calculate')
        self.calculations_url = reverse('calculations')

    def test_calculator_api_view_addition_positive_floats(self):
        data = {'num1': 2.5, 'num2': 3.7, 'operation': 'add'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 6.2)

    def test_calculator_api_view_addition_mixed_sign_floats(self):
        data = {'num1': 5.0, 'num2': -2.5, 'operation': 'add'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 2.5)

    def test_calculator_api_view_rejection_invalid_operand_format(self):
        data = {'num1': 'abc', 'num2': 1.0, 'operation': 'add'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Invalid number format.')

    def test_calculator_api_view_rejection_missing_operand(self):
        data = {'num1': 2.0, 'operation': 'add'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Missing parameters.')

    def test_calculator_api_view_subtraction_positive_floats(self):
        data = {'num1': 10.5, 'num2': 5.2, 'operation': 'subtract'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.3)

    def test_calculator_api_view_subtraction_negative_from_positive(self):
        data = {'num1': 7.0, 'num2': -3.5, 'operation': 'subtract'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 10.5)

    def test_calculator_api_view_rejection_subtraction_invalid_input(self):
        data = {'num1': 'abc', 'num2': 5.0, 'operation': 'subtract'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Invalid number format.')

    def test_calculator_api_view_rejection_subtraction_missing_input(self):
        data = {'num1': 10.0, 'operation': 'subtract'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Missing parameters.')

    def test_calculator_api_view_multiplication_positive_floats(self):
        data = {'num1': 2.5, 'num2': 4.0, 'operation': 'multiply'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 10.0)

    def test_calculator_api_view_multiplication_positive_negative_floats(self):
        data = {'num1': 3.2, 'num2': -2.0, 'operation': 'multiply'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -6.4)

    def test_calculator_api_view_rejection_multiplication_invalid_input(self):
        data = {'num1': 'abc', 'num2': 2.0, 'operation': 'multiply'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Invalid number format.')

    def test_calculator_api_view_rejection_multiplication_missing_input(self):
        data = {'num1': 2.0, 'operation': 'multiply'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Missing parameters.')

    def test_calculator_api_view_division_positive_floats(self):
        data = {'num1': 10.0, 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.0)

    def test_calculator_api_view_division_negative_positive_floats(self):
        data = {'num1': -15.0, 'num2': 3.0, 'operation': 'divide'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -5.0)

    def test_calculator_api_view_division_by_zero(self):
        data = {'num1': 5.0, 'num2': 0.0, 'operation': 'divide'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Division by zero is not allowed.')

    def test_calculator_api_view_division_invalid_data_types(self):
        data = {'num1': 'abc', 'num2': 5.0, 'operation': 'divide'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Invalid number format.')

    def test_get_calculations(self):
        Calculation.objects.create(num1=1.0, num2=2.0, operation='add', result=3.0)
        response = self.client.get(self.calculations_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['num1'], 1.0)
        self.assertEqual(response.data[0]['num2'], 2.0)
        self.assertEqual(response.data[0]['operation'], 'add')
        self.assertEqual(response.data[0]['result'], 3.0)