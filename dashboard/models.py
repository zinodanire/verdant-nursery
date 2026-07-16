from django.db import models


class SiteSettings(models.Model):

    site_name_ar = models.CharField(
        max_length=200,
        default="مشتلة الأطلس"
    )

    site_name_fr = models.CharField(
        max_length=200,
        default="Pépinière Atlas"
    )

    logo = models.ImageField(
        upload_to="settings/",
        blank=True,
        null=True
    )

    favicon = models.ImageField(
        upload_to="settings/",
        blank=True,
        null=True
    )

    hero_image = models.ImageField(
        upload_to="settings/",
        blank=True,
        null=True
    )

    phone = models.CharField(
        max_length=30,
        blank=True
    )

    whatsapp = models.CharField(
        max_length=30,
        blank=True
    )

    email = models.EmailField(
        blank=True
    )

    address = models.TextField(
        blank=True
    )

    google_maps = models.URLField(
        blank=True
    )

    facebook = models.URLField(
        blank=True
    )

    instagram = models.URLField(
        blank=True
    )

    tiktok = models.URLField(
        blank=True
    )

    youtube = models.URLField(
        blank=True
    )

    linkedin = models.URLField(
        blank=True
    )

    shipping_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    free_shipping_from = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    minimum_order_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    orders_enabled = models.BooleanField(
        default=True
    )

    show_prices = models.BooleanField(
        default=True
    )

    show_stock = models.BooleanField(
        default=True
    )

    maintenance_mode = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.site_name_ar