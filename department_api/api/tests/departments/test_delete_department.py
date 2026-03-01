from rest_framework.test import APITestCase, APIClient

from department.models import Department, Employee


class TestDeleteDepartment(APITestCase):

    @classmethod
    def setUpTestData(cls):
        cls.client = APIClient()
        cls.department_1 = Department.objects.create(
            name='Главное управление'
        )
        cls.employee_1 = Employee.objects.create(
            full_name='1',
            position='1',
            department_id=cls.department_1
        )

        cls.department_2 = Department.objects.create(
            name='Маркетинг',
            parent_id=cls.department_1
        )
        cls.employee_2 = Employee.objects.create(
            full_name='2',
            position='2',
            department_id=cls.department_2
        )

    def testDelete(self):
        query_parameters = {
            'mode': 'reassign',
            'reassign_to_department_id': self.department_1.id
        }
        url = f'/api/v1/departments/{self.department_2.id}/'

        response = self.client.delete(
            path=url,
            query_params=query_parameters
        )
        self.assertEqual(
            response.status_code,
            204
        )

        self.assertFalse(
            Department.objects.filter(
                pk=self.department_2.id
            ).exists()
        )
