from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models


class ItemType(models.Model):
    type_name = models.CharField(max_length=100)

    def __str__(self):
        return self.type_name


class Item(models.Model):
    item_name = models.CharField(max_length=100, verbose_name='Item Name')
    item_type = models.ForeignKey(
        ItemType,
        on_delete=models.CASCADE,
        verbose_name='Type',
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
    )

    def __str__(self):
        return self.item_name
