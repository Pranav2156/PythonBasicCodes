from django.core.validators import MinValueValidator
from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models.IntegerField(
        validators=[MinValueValidator(18, message="Student age must be at least 18.")]
    )
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
    )

    def __str__(self):
        return self.name