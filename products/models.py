from django.db import models
from django.core.exceptions import ValidationError
from django.utils.translation import get_language, gettext_lazy as _
from deep_translator import GoogleTranslator


# ==================================================
# AUTO TRANSLATE HELPER
# ==================================================

def auto_translate(text, target="fr", source="ar"):
    if not text:
        return ""

    try:
        return GoogleTranslator(
            source=source,
            target=target
        ).translate(text)
    except Exception:
        return ""


# ==================================================
# CATEGORY
# ==================================================

class Category(models.Model):

    name_ar = models.CharField(max_length=100)
    name_fr = models.CharField(max_length=100, blank=True)

    image = models.ImageField(
        upload_to="categories/",
        blank=True,
        null=True
    )

    @property
    def name(self):
        if get_language() == "fr" and self.name_fr:
            return self.name_fr
        return self.name_ar

    def save(self, *args, **kwargs):
        if self.name_ar and not self.name_fr:
            self.name_fr = auto_translate(self.name_ar)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


# ==================================================
# PRODUCT
# ==================================================

class Product(models.Model):

    LIGHT_CHOICES = [
        ("full_sun", _("شمس كاملة")),
        ("partial_shade", _("نصف ظل")),
        ("shade", _("ظل")),
    ]

    WATERING_CHOICES = [
        ("low", _("قليل")),
        ("medium", _("متوسط")),
        ("high", _("كثير")),
    ]

    # ======================
    # BASIC
    # ======================

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products"
    )

    name_ar = models.CharField(max_length=200)
    name_fr = models.CharField(max_length=200, blank=True)

    description_ar = models.TextField()
    description_fr = models.TextField(blank=True)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="السعر الأساسي"
    )

    image = models.ImageField(upload_to="products/")

    stock = models.PositiveIntegerField(default=0)

    minimum_order_quantity = models.PositiveIntegerField(default=1)

    # ======================
    # TREE DETAILS
    # ======================

    age = models.CharField(max_length=100, blank=True, null=True)
    age_fr = models.CharField(max_length=100, blank=True)

    height = models.CharField(max_length=100, blank=True, null=True)
    height_fr = models.CharField(max_length=100, blank=True)

    origin = models.CharField(max_length=200, blank=True, null=True)
    origin_fr = models.CharField(max_length=200, blank=True)

    soil_type = models.CharField(max_length=200, blank=True, null=True)
    soil_type_fr = models.CharField(max_length=200, blank=True)

    climate = models.CharField(max_length=200, blank=True, null=True)
    climate_fr = models.CharField(max_length=200, blank=True)

    region = models.CharField(max_length=200, blank=True, null=True)
    region_fr = models.CharField(max_length=200, blank=True)

    planting_season = models.CharField(max_length=150, blank=True, null=True)
    planting_season_fr = models.CharField(max_length=150, blank=True)

    growth_rate = models.CharField(max_length=100, blank=True, null=True)
    growth_rate_fr = models.CharField(max_length=100, blank=True)

    usage = models.CharField(max_length=200, blank=True, null=True)
    usage_fr = models.CharField(max_length=200, blank=True)

    color = models.CharField(max_length=100, blank=True, null=True)
    color_fr = models.CharField(max_length=100, blank=True)

    light = models.CharField(
        max_length=30,
        choices=LIGHT_CHOICES,
        default="full_sun"
    )

    watering = models.CharField(
        max_length=30,
        choices=WATERING_CHOICES,
        default="medium"
    )

    fragrance = models.BooleanField(default=False)
    evergreen = models.BooleanField(default=False)
    fruiting = models.BooleanField(default=False)

    # ======================
    # FLAGS
    # ======================

    is_featured = models.BooleanField(default=False)
    is_new = models.BooleanField(default=False)
    best_seller = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
        # ======================
    # LANGUAGE PROPERTIES
    # ======================

    @property
    def name(self):
        if get_language() == "fr" and self.name_fr:
            return self.name_fr
        return self.name_ar

    @property
    def description(self):
        if get_language() == "fr" and self.description_fr:
            return self.description_fr
        return self.description_ar

    @property
    def age_display(self):
        if get_language() == "fr" and self.age_fr:
            return self.age_fr
        return self.age

    @property
    def height_display(self):
        if get_language() == "fr" and self.height_fr:
            return self.height_fr
        return self.height

    @property
    def origin_display(self):
        if get_language() == "fr" and self.origin_fr:
            return self.origin_fr
        return self.origin

    @property
    def soil_type_display(self):
        if get_language() == "fr" and self.soil_type_fr:
            return self.soil_type_fr
        return self.soil_type

    @property
    def climate_display(self):
        if get_language() == "fr" and self.climate_fr:
            return self.climate_fr
        return self.climate

    @property
    def region_display(self):
        if get_language() == "fr" and self.region_fr:
            return self.region_fr
        return self.region

    @property
    def planting_season_display(self):
        if get_language() == "fr" and self.planting_season_fr:
            return self.planting_season_fr
        return self.planting_season

    @property
    def growth_rate_display(self):
        if get_language() == "fr" and self.growth_rate_fr:
            return self.growth_rate_fr
        return self.growth_rate

    @property
    def usage_display(self):
        if get_language() == "fr" and self.usage_fr:
            return self.usage_fr
        return self.usage

    @property
    def color_display(self):
        if get_language() == "fr" and self.color_fr:
            return self.color_fr
        return self.color

    # ======================
    # AUTO TRANSLATE
    # ======================

    def save(self, *args, **kwargs):

        translations = {
            "name_fr": self.name_ar,
            "description_fr": self.description_ar,
            "age_fr": self.age,
            "height_fr": self.height,
            "origin_fr": self.origin,
            "soil_type_fr": self.soil_type,
            "climate_fr": self.climate,
            "region_fr": self.region,
            "planting_season_fr": self.planting_season,
            "growth_rate_fr": self.growth_rate,
            "usage_fr": self.usage,
            "color_fr": self.color,
        }

        for field, value in translations.items():
            if value and not getattr(self, field):
                setattr(self, field, auto_translate(value))

        super().save(*args, **kwargs)

    # ======================
    # BULK PRICE
    # ======================

    def get_price_by_quantity(self, quantity):

        bulk_price = self.bulk_prices.filter(
            min_quantity__lte=quantity
        ).filter(
            models.Q(max_quantity__gte=quantity) |
            models.Q(max_quantity__isnull=True)
        ).order_by("-min_quantity").first()

        if bulk_price:
            return bulk_price.price

        return self.price

    def __str__(self):
        return self.name
    # ==================================================
# BULK PRICING
# ==================================================

class ProductBulkPrice(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="bulk_prices"
    )

    min_quantity = models.PositiveIntegerField(
        verbose_name="من كمية"
    )

    max_quantity = models.PositiveIntegerField(
        blank=True,
        null=True,
        verbose_name="إلى كمية"
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="السعر للقطعة"
    )

    class Meta:
        ordering = ["min_quantity"]

    def __str__(self):
        if self.max_quantity:
            return f"{self.min_quantity} - {self.max_quantity} : {self.price} دج"
        return f"{self.min_quantity}+ : {self.price} دج"


# ==================================================
# PRODUCT GALLERY (MAX 5 IMAGES)
# ==================================================

class ProductImage(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="gallery"
    )

    image = models.ImageField(
        upload_to="products/gallery/"
    )

    order = models.PositiveIntegerField(
        default=0
    )

    class Meta:
        ordering = ["order"]

    def clean(self):

        if self.product_id:

            qs = ProductImage.objects.filter(
                product=self.product
            )

            if self.pk:
                qs = qs.exclude(pk=self.pk)

            if qs.count() >= 5:
                raise ValidationError(
                    "لا يمكن إضافة أكثر من 5 صور لهذا المنتج."
                )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.product.name} - صورة {self.order}"


# ==================================================
# PRODUCT VIDEO
# ==================================================

class ProductVideo(models.Model):

    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        related_name="video"
    )

    video = models.FileField(
        upload_to="products/videos/",
        blank=True,
        null=True
    )

    def __str__(self):
        return self.product.name