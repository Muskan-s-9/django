from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100)

    length = models.FloatField()
    width = models.FloatField()
    height = models.FloatField()

    weight = models.FloatField()

class Box(models.Model):
    name = models.CharField(max_length=100)

    length = models.FloatField()
    width = models.FloatField()
    height = models.FloatField()

    max_weight = models.FloatField()
    cost = models.DecimalField(max_digits=10, decimal_places=2)

class Order(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)

class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items"
    )

    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)