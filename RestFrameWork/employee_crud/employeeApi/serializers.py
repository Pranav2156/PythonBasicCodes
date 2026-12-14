from .models import EmployeeEntity
from rest_framework import serializers

class EmployeeEntitySerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeEntity
        fields='__all__'