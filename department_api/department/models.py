from django.db import models


DEPARTMENT_NAME_MAX_LENGTH = 1200
EMPLOYEE_FULL_NAME_MAX_LENGTH = 1200
EMPLOYEE_POSITION_MAX_LENGTH = 1200


class CreatedAtMixin(models.Model):
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Время внесения в БД'
    )

    class Meta:
        abstract = True


class Department(
    CreatedAtMixin,
    models.Model
):
    name = models.CharField(
        max_length=DEPARTMENT_NAME_MAX_LENGTH,
        verbose_name='Название'
    )
    parent_id = models.ForeignKey(
        'Department',
        models.CASCADE,
        null=True,
        related_name='children',
        verbose_name='Вышестоящее подразделение'
    )

    class Meta:
        verbose_name = 'Подразделение'
        verbose_name_plural = 'Подразделения'

    def __str__(self):
        return self.name


class Employee(
    CreatedAtMixin,
    models.Model
):
    department_id = models.ForeignKey(
        Department,
        models.CASCADE,
        related_name='employees',
        verbose_name='Подразделение'
    )
    full_name = models.CharField(
        max_length=EMPLOYEE_FULL_NAME_MAX_LENGTH,
        verbose_name='Полное имя'
    )
    position = models.CharField(
        max_length=EMPLOYEE_POSITION_MAX_LENGTH,
        verbose_name='Должность'
    )
    hired_at = models.DateField(
        null=True,
        verbose_name='Дата найма'
    )

    class Meta:
        verbose_name = 'Сотрудник'
        verbose_name_plural = 'Сотрудники'

    def __str__(self):
        return f'{self.full_name}: {self.position}'