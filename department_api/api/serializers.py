from rest_framework import serializers
from django.shortcuts import get_object_or_404

from department.models import Department, Employee


MIN_DEPTH_VALUE = 1
MAX_DEPTH_VALUE = 5
DEFAULT_DEPTH_VALUE = 1
DEFAULT_EMPLOYEE_INCLUSION_POLICY = True


class DepartmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Department
        fields = (
            'id',
            'name',
            'parent_id',
            'created_at'
        )
        read_only_fields = (
            'id',
            'created_at'
        )


class EmployeeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Employee
        fields = (
            'id',
            'department_id',
            'full_name',
            'position',
            'hired_at',
            'created_at'
        )
        read_only_fields = (
            'id',
            'department_id',
            'created_at'
        )

    def create(self, validated_data):
        return super().create({
            **validated_data,
            **{'department_id': get_object_or_404(
                Department,
                pk=self.context['department_id']
            )}
        })


class DepartmentJoinedSerializer(serializers.ModelSerializer):
    department = DepartmentSerializer(source='*', read_only=True)
    employees = serializers.SerializerMethodField(
        method_name='get_employees',
        required=False
    )
    children = serializers.SerializerMethodField(
        method_name='get_child_departments',
        required=False
    )

    class Meta:
        model = Department
        fields = (
            'department',
            'employees',
            'children'
        )

    def get_child_departments(self, obj):
        depth = self.context['depth']

        if depth > 0:
            modified_context = self.context
            modified_context['depth'] -= 1
            return [
                DepartmentJoinedSerializer(
                    instance=child_department,
                    context=modified_context
            ).data
                for child_department in obj.children.all()
            ]
        else:
            return None

    def get_employees(self, obj):
        if self.context['include_employees']:
            return [
                EmployeeSerializer(instance=employee).data
                for employee in obj.employees.all()
            ]
        else:
            return None


class DepartmentJoinedQueryParameterSerializer(serializers.Serializer):
    depth = serializers.IntegerField(
        min_value=MIN_DEPTH_VALUE,
        max_value=MAX_DEPTH_VALUE,
        default=DEFAULT_DEPTH_VALUE
    )
    include_employees = serializers.BooleanField(
        default=DEFAULT_EMPLOYEE_INCLUSION_POLICY
    )


class DepartmentDeleteQueryParameterSerializer(serializers.Serializer):
    mode = serializers.RegexField(r'^(cascade|reassign)$')
    reassign_to_department_id = serializers.IntegerField(required=False)