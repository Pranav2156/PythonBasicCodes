from django.core.validators import MinValueValidator
from django.db import models


class MembershipType(models.Model):
    type_name = models.CharField(max_length=100)

    def __str__(self):
        return self.type_name


class Member(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    city = models.CharField(max_length=100)
    membership = models.ForeignKey(
        MembershipType,
        on_delete=models.CASCADE,
    )

    def __str__(self):
        return self.name
