from json import loads

from rest_framework.test import APITestCase, APIClient

from department.models import Department, Employee
from api.tests.utils import timestamp_to_drf_format


class TestGetDepartment(APITestCase):

    @classmethod
    def setUpTestData(cls):
        cls.client =  APIClient()
        cls.department_1 = Department.objects.create(
            name='Главное управление'
        )
        cls.employee_1_1 = Employee.objects.create(
            full_name= '1 1',
            position= '1 1',
            department_id=cls.department_1
        )
        cls.employee_1_2 = Employee.objects.create(
            full_name='1 2',
            position='1 2',
            department_id=cls.department_1
        )
        cls.department_2 = Department.objects.create(
            name='Маркетинг',
            parent_id=cls.department_1
        )
        cls.employee_2_1 = Employee.objects.create(
            full_name='2 1',
            position='2 1',
            department_id=cls.department_2
        )
        cls.employee_2_2 = Employee.objects.create(
            full_name='2 2',
            position='2 2',
            department_id=cls.department_2
        )
        cls.department_3 = Department.objects.create(
            name='Видео продакшн',
            parent_id=cls.department_2
        )
        cls.employee_3_1 = Employee.objects.create(
            full_name='3 1',
            position='3 1',
            department_id=cls.department_3
        )
        cls.employee_3_2 = Employee.objects.create(
            full_name='3 2',
            position='3 2',
            department_id=cls.department_3
        )

    def testGet(self):
        query_parameters = {
            'depth': 1,
            'include_employees': True
        }
        url = f'/api/v1/departments/{self.department_1.id}/'

        response = self.client.get(
            path=url,
            query_params=query_parameters
        )
        self.assertEqual(
            response.status_code,
            200
        )

        response_data = loads(response.text)
        expected_response = {
          "department": {
            "id": self.department_1.id,
            "name": "Главное управление",
            "parent_id": None,
            "created_at": timestamp_to_drf_format(self.department_1.created_at)
          },
          "employees": [
            {
              "id": self.employee_1_1.id,
              "department_id": self.department_1.id,
              "full_name": "1 1",
              "position": "1 1",
              "hired_at": None,
              "created_at": timestamp_to_drf_format(self.employee_1_1.created_at)
            },
            {
              "id": self.employee_1_2.id,
              "department_id": self.department_1.id,
              "full_name": "1 2",
              "position": "1 2",
              "hired_at": None,
              "created_at": timestamp_to_drf_format(self.employee_1_2.created_at)
            }
          ],
          "children": [
            {
              "department": {
                "id": self.department_2.id,
                "name": "Маркетинг",
                "parent_id": self.department_1.id,
                "created_at": timestamp_to_drf_format(self.department_2.created_at)
              },
              "employees": [
                {
                  "id": self.employee_2_1.id,
                  "department_id": self.department_2.id,
                  "full_name": "2 1",
                  "position": "2 1",
                  "hired_at": None,
                  "created_at": timestamp_to_drf_format(self.employee_2_1.created_at)
                },
                {
                  "id": self.employee_2_2.id,
                  "department_id": self.department_2.id,
                  "full_name": "2 2",
                  "position": "2 2",
                  "hired_at": None,
                  "created_at": timestamp_to_drf_format(self.employee_2_2.created_at)
                }
              ],
              "children": None
            }
          ]
        }
        self.assertEqual(
            response_data,
            expected_response
        )

