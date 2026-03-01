from json import loads

from rest_framework.test import APITestCase, APIClient

from department.models import Department
from api.tests.utils import timestamp_to_drf_format


class TestUpdateDepartment(APITestCase):

    @classmethod
    def setUpTestData(cls):
        cls.client =  APIClient()
        cls.head_department = Department.objects.create(
            name='Главное управление'
        )
        cls.marketing_department = Department.objects.create(
            name='Маркетинг',
            parent_id=cls.head_department
        )

    def testUpdate(self):
        data = {
            'name': 'Аналитика',
            'parent_id': ''
        }
        url = f'/api/v1/departments/{self.marketing_department.id}/'

        response = self.client.patch(
            path=url,
            data=data
        )
        self.assertEqual(
            response.status_code,
            200
        )

        response_data = loads(response.text)
        self.assertIn(
            'id',
            response_data.keys()
        )
        expected_response = {
            'name': 'Аналитика',
            'parent_id': None,
            'id': self.marketing_department.id,
            'created_at': timestamp_to_drf_format(
                self.marketing_department.created_at
            )
        }
        self.assertEqual(
            response_data,
            expected_response
        )

