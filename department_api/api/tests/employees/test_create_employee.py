from json import loads

from rest_framework.test import APITestCase, APIClient

from department.models import Department, Employee
from api.tests.utils import timestamp_to_drf_format


class TestCreateEmployee(APITestCase):

    @classmethod
    def setUpTestData(cls):
        cls.client =  APIClient()
        cls.head_department = Department.objects.create(
            name='Главное управление'
        )

    def testCreate(self):
        data = {
            'full_name': 'Иванов Иван Ивановыч',
            'position': 'Бухгалтер',
            'hired_at': '2020-06-07'
        }

        url = f'/api/v1/departments/{self.head_department.id}/employees/'

        response = self.client.post(
            path=url,
            data=data
        )
        self.assertEqual(
            response.status_code,
            201
        )

        response_data = loads(response.text)
        self.assertIn(
            'id',
            response_data.keys()
        )
        created_object = Employee.objects.get(id=response_data['id'])
        expected_response = data | {
            'id': created_object.id,
            'created_at': timestamp_to_drf_format(created_object.created_at),
            'department_id': self.head_department.id
        }
        self.assertEqual(
            response_data,
            expected_response
        )

