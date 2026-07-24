from django.db import models
from django.conf import settings


# ==========================================
# CUSTOMER PROFILE
# ==========================================

class CustomerProfile(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="customerprofile",
    )

    phone = models.CharField(
        max_length=20,
        unique=True,
    )

    avatar = models.ImageField(
        upload_to="profiles/",
        null=True,
        blank=True,
    )

    birth_date = models.DateField(
        null=True,
        blank=True,
    )

    address = models.CharField(
        max_length=255,
        blank=True,
        null=True,
    )

    city = models.CharField(
        max_length=100,
        blank=True,
        null=True,
    )

    wilaya = models.CharField(
        max_length=100,
        blank=True,
        null=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )


    def __str__(self):

        return self.user.get_full_name() or self.user.username



# ==========================================
# SELLER PROFILE
# ==========================================

class SellerProfile(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="seller_profile"
    )


    shop_name = models.CharField(
        max_length=200,
        default="مشتلة الأطلس",
    )


    phone = models.CharField(
        max_length=20,
        blank=True,
        null=True,
    )


    address = models.CharField(
        max_length=255,
        blank=True,
        null=True,
    )


    created_at = models.DateTimeField(
        auto_now_add=True,
    )


    updated_at = models.DateTimeField(
        auto_now=True,
    )


    def __str__(self):

        return self.shop_name