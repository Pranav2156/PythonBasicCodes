from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView

from .models import Employee


class EmployeeListView(ListView):
    model = Employee
    template_name = 'employee_list.html'
    context_object_name = 'employees'


class EmployeeDetailView(DetailView):
    model = Employee
    template_name = 'employee_detail.html'


class EmployeeCreateView(CreateView):
    model = Employee
    fields = '__all__'
    template_name = 'employee_form.html'
    success_url = reverse_lazy('employee_list')
