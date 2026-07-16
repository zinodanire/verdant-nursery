from django.db import models


class Category(models.Model):

    name_ar = models.CharField(
        max_length=100
    )

    name_fr = models.CharField(
        max_length=100
    )

    image = models.ImageField(
        upload_to="categories/",
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name_ar


class Product(models.Model):

    # ======================
    # CHOICES
    # ======================

    LIGHT_CHOICES = [
        ("full_sun", "شمس كاملة"),
        ("partial_shade", "نصف ظل"),
        ("shade", "ظل"),
    ]

    WATERING_CHOICES = [
        ("low", "قليل"),
        ("medium", "متوسط"),
        ("high", "كثير"),
    ]

    # ======================
    # BASIC
    # ======================

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products"
    )

    name_ar = models.CharField(
        max_length=200
    )

    name_fr = models.CharField(
        max_length=200
    )

    description_ar = models.TextField()

    description_fr = models.TextField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    image = models.ImageField(
        upload_to="products/"
    )

    stock = models.PositiveIntegerField(
        default=0
    )

    minimum_order_quantity = models.PositiveIntegerField(
        default=1
    )

    # ======================
    # TREE INFORMATION
    # ======================

    age = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    height = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    origin = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    soil_type = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    climate = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    light = models.CharField(
        max_length=30,
        choices=LIGHT_CHOICES,
        default="full_sun",
        blank=True
    )

    watering = models.CharField(
        max_length=30,
        choices=WATERING_CHOICES,
        default="medium",
        blank=True
    )

    region = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    planting_season = models.CharField(
        max_length=150,
        blank=True,
        null=True
    )

    growth_rate = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    usage = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    color = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    fragrance = models.BooleanField(
        default=False
    )

    evergreen = models.BooleanField(
        default=False
    )

    fruiting = models.BooleanField(
        default=False
    )

    # ======================
    # FLAGS
    # ======================

    is_featured = models.BooleanField(
        default=False
    )

    is_new = models.BooleanField(
        default=False
    )

    best_seller = models.BooleanField(
        default=False
    )

    # ======================
    # DATES
    # ======================

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.name_ar