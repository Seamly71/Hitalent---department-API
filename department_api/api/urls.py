from django.urls import path, include
from rest_framework.routers import SimpleRouter

from api.views import EmployeeViewSet, DepartmentViewSet


v1_router = SimpleRouter()
v1_router.register(
    r'departments/(?P<id>\d+)/employees',
    EmployeeViewSet,
    'employees'
)
v1_router.register(
    'departments',
    DepartmentViewSet,
    'departments'
)


urlpatterns = [
    path('v1/', include(v1_router.urls))
]

app_name = 'api'