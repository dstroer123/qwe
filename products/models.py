from django.db import models
from django.core.exceptions import ValidationError

def validate_positive(value):
    if value < 0:
        raise ValidationError("Значение должно быть >= 0")

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField(validators=[validate_positive])
    quantity = models.IntegerField(validators=[validate_positive])

    def get_id_and_name(self):
        return {
            "id": self.id,
            "name": self.name
        }

    def total_price(self):
        return self.price * self.quantity

    def __str__(self):
        return self.name