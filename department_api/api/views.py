from rest_framework.viewsets import GenericViewSet
from rest_framework.mixins import (
    CreateModelMixin,
    UpdateModelMixin,
    RetrieveModelMixin,
    DestroyModelMixin
)
from django.shortcuts import get_object_or_404

from api.serializers import (
    DepartmentSerializer,
    EmployeeSerializer,
    DepartmentJoinedSerializer,
    DepartmentJoinedQueryParameterSerializer,
    DepartmentDeleteQueryParameterSerializer
)
from department.models import Department, Employee


class DepartmentViewSet(
    CreateModelMixin,
    RetrieveModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
    GenericViewSet
):
    queryset = Department.objects.select_related()
    http_method_names = ('post', 'get', 'patch', 'delete')
    lookup_url_kwarg = 'id'

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return DepartmentJoinedSerializer
        return DepartmentSerializer

    def get_serializer_context(self):
        context = super().get_serializer_context()
        if self.action == 'retrieve':
            query_serializer = DepartmentJoinedQueryParameterSerializer(
                data=self.request.query_params
            )
            query_serializer.is_valid(raise_exception=True)
            context = {**context, **query_serializer.validated_data}
        return context

    def perform_destroy(self, instance):
        query_serializer = DepartmentDeleteQueryParameterSerializer(
            data=self.request.query_params
        )
        query_serializer.is_valid(raise_exception=True)
        query_data = query_serializer.validated_data

        if query_data['mode'] == 'cascade':
            return super().perform_destroy(instance)

        reassign_to = get_object_or_404(
            Department,
            pk=query_data['reassign_to_department_id']
        )
        for employee in instance.employees.all():
            employee.department_id = reassign_to
        Employee.objects.bulk_update(
            instance.employees.all(),
            ['department_id']
        )
        for child in instance.children.all():
            child.parent_id = None
        Department.objects.bulk_update(
            instance.children.all(),
            ['parent_id']
        )

        return super().perform_destroy(instance)


class EmployeeViewSet(
    CreateModelMixin,
    GenericViewSet
):
    queryset = Employee.objects.select_related()
    serializer_class = EmployeeSerializer

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['department_id'] = self.kwargs['id']
        return context
