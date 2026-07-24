from django.db import models
from django.contrib.auth.models import User
from django.conf import settings


# ==================================================
# SITE SETTINGS
# ==================================================

class SiteSettings(models.Model):

    # =========================
    # BASIC INFO
    # =========================

    site_name_ar = models.CharField(
        "اسم الموقع بالعربية",
        max_length=200,
        default="مشتلة الأطلس"
    )

    site_name_fr = models.CharField(
        "اسم الموقع بالفرنسية",
        max_length=200,
        default="Pépinière Atlas"
    )

    # =========================
    # MEDIA
    # =========================

    logo = models.ImageField(
        "شعار الموقع",
        upload_to="settings/",
        blank=True,
        null=True
    )

    favicon = models.ImageField(
        "أيقونة الموقع",
        upload_to="settings/",
        blank=True,
        null=True
    )

    hero_image = models.ImageField(
        "الصورة الرئيسية",
        upload_to="settings/",
        blank=True,
        null=True
    )

    # =========================
    # CONTACT
    # =========================

    phone = models.CharField(
        "الهاتف",
        max_length=30,
        blank=True
    )

    whatsapp = models.CharField(
        "واتساب",
        max_length=30,
        blank=True
    )

    email = models.EmailField(
        "البريد الإلكتروني",
        blank=True
    )

    address = models.TextField(
        "العنوان",
        blank=True
    )

    google_maps = models.URLField(
        "رابط خرائط Google",
        blank=True
    )

    # =========================
    # SOCIAL MEDIA
    # =========================

    facebook = models.URLField(
        "فيسبوك",
        blank=True
    )

    instagram = models.URLField(
        "انستغرام",
        blank=True
    )

    tiktok = models.URLField(
        "تيك توك",
        blank=True
    )

    youtube = models.URLField(
        "يوتيوب",
        blank=True
    )

    linkedin = models.URLField(
        "لينكدإن",
        blank=True
    )

    # =========================
    # ORDERS & SHIPPING
    # =========================

    shipping_price = models.DecimalField(
        "سعر التوصيل",
        max_digits=10,
        decimal_places=2,
        default=0
    )

    free_shipping_from = models.DecimalField(
        "الشحن المجاني ابتداء من",
        max_digits=10,
        decimal_places=2,
        default=0
    )

    minimum_order_price = models.DecimalField(
        "الحد الأدنى للطلب",
        max_digits=10,
        decimal_places=2,
        default=0
    )

    # =========================
    # WEBSITE CONTROL
    # =========================

    orders_enabled = models.BooleanField(
        "تفعيل الطلبات",
        default=True
    )

    show_prices = models.BooleanField(
        "إظهار الأسعار",
        default=True
    )

    show_stock = models.BooleanField(
        "إظهار المخزون",
        default=True
    )

    maintenance_mode = models.BooleanField(
        "وضع الصيانة",
        default=False
    )

    # =========================
    # SYSTEM
    # =========================

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        verbose_name = "إعدادات الموقع"
        verbose_name_plural = "إعدادات الموقع"

    def save(self, *args, **kwargs):
        """
        يسمح بوجود سجل واحد فقط للإعدادات.
        """
        if not self.pk and SiteSettings.objects.exists():
            self.pk = SiteSettings.objects.first().pk

        super().save(*args, **kwargs)

    def __str__(self):
        return self.site_name_ar


# ==================================================
# ACTIVITY LOG
# ==================================================

class ActivityLog(models.Model):

    ACTION_CHOICES = [
        ("login", "تسجيل دخول"),
        ("logout", "تسجيل خروج"),
        ("create", "إضافة"),
        ("update", "تعديل"),
        ("delete", "حذف"),
        ("security", "حماية"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="المستخدم"
    )

    action = models.CharField(
        max_length=50,
        choices=ACTION_CHOICES,
        verbose_name="العملية"
    )

    description = models.TextField(
        verbose_name="التفاصيل"
    )

    ip_address = models.GenericIPAddressField(
        null=True,
        blank=True,
        verbose_name="عنوان IP"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="التاريخ"
    )

    class Meta:
        verbose_name = "سجل النشاط"
        verbose_name_plural = "سجل النشاط"
        ordering = ["-created_at"]

    def __str__(self):
        username = self.user.username if self.user else "Unknown"
        return f"{username} - {self.get_action_display()}"
        # ==================================================
# EXPENSES
# ==================================================

class Expense(models.Model):

    CATEGORY_CHOICES = [

        ("purchase", "شراء منتجات"),

        ("shipping", "مصاريف التوصيل"),

        ("marketing", "إعلانات وتسويق"),

        ("salary", "رواتب"),

        ("maintenance", "صيانة"),

        ("other", "أخرى"),

    ]


    title = models.CharField(
        "اسم المصروف",
        max_length=200
    )


    amount = models.DecimalField(
        "المبلغ",
        max_digits=12,
        decimal_places=2
    )


    category = models.CharField(
        "نوع المصروف",
        max_length=50,
        choices=CATEGORY_CHOICES,
        default="other"
    )


    description = models.TextField(
        "تفاصيل",
        blank=True,
        null=True
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )


    updated_at = models.DateTimeField(
        auto_now=True
    )


    class Meta:

        verbose_name = "مصروف"

        verbose_name_plural = "المصاريف"

        ordering = [
            "-created_at"
        ]


    def __str__(self):

        return f"{self.title} - {self.amount} DA"