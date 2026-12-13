from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='employee_list', permanent=False)),
    path('admin/', admin.site.urls),
    path('employees/', include('Employees.urls')),
]
