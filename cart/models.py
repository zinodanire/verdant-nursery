from django.db import models
from products.models import Product


class Cart(models.Model):

    session_key = models.CharField(
        max_length=100,
        unique=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )


    def __str__(self):
        return self.session_key



class CartItem(models.Model):

    cart = models.ForeignKey(
        Cart,
        on_delete=models.CASCADE,
        related_name="items"
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(
        default=1
    )

    def unit_price(self):
        return self.product.get_price_by_quantity(self.quantity)

    def total_price(self):
        return self.unit_price() * self.quantity

    def __str__(self):
        return f"{self.product.name_ar} x {self.quantity}"