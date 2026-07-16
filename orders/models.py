from django.db import models


class Wilaya(models.Model):

    name = models.CharField(
        max_length=100
    )

    def __str__(self):
        return self.name


class Commune(models.Model):

    wilaya = models.ForeignKey(
        Wilaya,
        on_delete=models.CASCADE,
        related_name="communes"
    )

    name = models.CharField(
        max_length=100
    )

    def __str__(self):
        return self.name


class Order(models.Model):

    STATUS_CHOICES = [

        ("pending", "قيد المراجعة"),

        ("confirmed", "تم التأكيد"),

        ("cancelled", "ملغاة"),

    ]

    customer_name = models.CharField(
        max_length=200
    )

    phone = models.CharField(
        max_length=30
    )

    wilaya = models.ForeignKey(
        Wilaya,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    commune = models.ForeignKey(
        Commune,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    address = models.TextField()

    notes = models.TextField(
        blank=True,
        null=True
    )

    total_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"#{self.id} - {self.customer_name}"


class OrderItem(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items"
    )

    product_name = models.CharField(
        max_length=200
    )

    quantity = models.PositiveIntegerField()

    price = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    subtotal = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    def __str__(self):
        return self.product_name