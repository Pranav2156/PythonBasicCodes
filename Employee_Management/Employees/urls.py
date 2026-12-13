from django.urls import path

from .views import EmployeeCreateView, EmployeeDetailView, EmployeeListView

urlpatterns = [
    path('', EmployeeListView.as_view(), name='employee_list'),
    path('add/', EmployeeCreateView.as_view(), name='employee_add'),
    path('<int:pk>/', EmployeeDetailView.as_view(), name='employee_detail'),
]
