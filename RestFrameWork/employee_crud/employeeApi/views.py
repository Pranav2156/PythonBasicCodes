from rest_framework import viewsets
from .models import EmployeeEntity
from .serializers import EmployeeEntitySerializer


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = EmployeeEntity.objects.all()
    serializer_class = EmployeeEntitySerializer
# Create your views here.
