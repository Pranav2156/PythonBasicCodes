from .models import StudentEntity
from rest_framework import serializers

class StudentEntitySerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentEntity
        fields= '__all__'

        