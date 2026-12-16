from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView
)
from .models import Employee
# Create your views here.

class EmployeeListView(ListView):
    model = Employee
    template_name = "employees/employee_list.html"
    context_object_name = "employees"


class EmployeeCreateView(CreateView):
    model = Employee
    friends = [
        'name',
        'email',
        'department',
        'salary',
    ]
    template_name = 'employees/employee_form.html'
    success_url = reverse_lazy('employees_list')

class EmployeeUpdateView(UpdateView):
    model = Employee
    friends = [
        'name',
        'email',
        'department',
        'salary',
    ]
    template_name = 'employees/employee_form.html'
    success_url = reverse_lazy('employees_list')

class EmployeeDeleteView(DeleteView):
    model = Employee
    template_name = 'employees/employee_form.html'
    success_url = reverse_lazy('employees_list')