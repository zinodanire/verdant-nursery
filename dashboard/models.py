from django.db import models
from django.contrib.auth.models import User


# ==================================================
# SITE SETTINGS
# ==================================================

class SiteSettings(models.Model):

    # ==================================================
    # BASIC INFORMATION
    # ==================================================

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

    site_description_ar = models.TextField(
        "وصف الموقع بالعربية",
        blank=True
    )

    site_description_fr = models.TextField(
        "وصف الموقع بالفرنسية",
        blank=True
    )

    slogan_ar = models.CharField(
        "الشعار بالعربية",
        max_length=255,
        blank=True
    )

    slogan_fr = models.CharField(
        "الشعار بالفرنسية",
        max_length=255,
        blank=True
    )

    # ==================================================
    # LOGO & IMAGES
    # ==================================================

    logo = models.ImageField(
        "الشعار",
        upload_to="settings/",
        blank=True,
        null=True
    )

    favicon = models.ImageField(
        "Favicon",
        upload_to="settings/",
        blank=True,
        null=True
    )

    hero_image = models.ImageField(
        "صورة الغلاف",
        upload_to="settings/",
        blank=True,
        null=True
    )

    # ==================================================
    # CONTACT
    # ==================================================

    phone = models.CharField(
        "الهاتف الأول",
        max_length=30,
        blank=True
    )

    phone2 = models.CharField(
        "الهاتف الثاني",
        max_length=30,
        blank=True
    )

    whatsapp = models.CharField(
        "واتساب",
        max_length=30,
        blank=True
    )

    whatsapp_link = models.URLField(
        "رابط واتساب",
        blank=True
    )

    email = models.EmailField(
        "البريد الإلكتروني الأول",
        blank=True
    )

    email2 = models.EmailField(
        "البريد الإلكتروني الثاني",
        blank=True
    )

    website = models.URLField(
        "الموقع الإلكتروني",
        blank=True
    )

    address = models.TextField(
        "العنوان",
        blank=True
    )

    postal_code = models.CharField(
        "الرمز البريدي",
        max_length=30,
        blank=True
    )

    city = models.CharField(
        "المدينة",
        max_length=100,
        blank=True
    )

    state = models.CharField(
        "الولاية",
        max_length=100,
        blank=True
    )

    country = models.CharField(
        "الدولة",
        max_length=100,
        blank=True
    )

    google_maps = models.URLField(
        "رابط خرائط Google",
        blank=True
    )

    google_business = models.URLField(
        "Google Business",
        blank=True
    )

    # ==================================================
    # ORDERS & SHIPPING
    # ==================================================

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

    estimated_delivery_days = models.PositiveIntegerField(
        "مدة التوصيل بالأيام",
        default=3
    )

    currency = models.CharField(
        "العملة",
        max_length=20,
        default="DZD"
    )

    # ==================================================
    # STORE SETTINGS
    # ==================================================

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

    allow_guest_checkout = models.BooleanField(
        "السماح بالشراء بدون حساب",
        default=True
    )

    enable_reviews = models.BooleanField(
        "تفعيل التقييمات",
        default=True
    )

    enable_wishlist = models.BooleanField(
        "تفعيل المفضلة",
        default=True
    )

    enable_compare = models.BooleanField(
        "تفعيل المقارنة",
        default=False
    )
        # ==================================================
    # WORKING HOURS
    # ==================================================

    working_hours_ar = models.TextField(
        "ساعات العمل بالعربية",
        blank=True
    )

    working_hours_fr = models.TextField(
        "ساعات العمل بالفرنسية",
        blank=True
    )

    # ==================================================
    # MAINTENANCE
    # ==================================================

    maintenance_message_ar = models.TextField(
        "رسالة الصيانة بالعربية",
        blank=True
    )

    maintenance_message_fr = models.TextField(
        "رسالة الصيانة بالفرنسية",
        blank=True
    )

    # ==================================================
    # SEO
    # ==================================================

    seo_title_ar = models.CharField(
        "عنوان SEO بالعربية",
        max_length=255,
        blank=True
    )

    seo_title_fr = models.CharField(
        "عنوان SEO بالفرنسية",
        max_length=255,
        blank=True
    )

    seo_description_ar = models.TextField(
        "وصف SEO بالعربية",
        blank=True
    )

    seo_description_fr = models.TextField(
        "وصف SEO بالفرنسية",
        blank=True
    )

    seo_keywords = models.TextField(
        "الكلمات المفتاحية",
        blank=True
    )

    # ==================================================
    # ANALYTICS
    # ==================================================

    google_analytics_id = models.CharField(
        "Google Analytics ID",
        max_length=100,
        blank=True
    )

    google_tag_manager = models.CharField(
        "Google Tag Manager",
        max_length=100,
        blank=True
    )

    facebook_pixel = models.CharField(
        "Facebook Pixel ID",
        max_length=100,
        blank=True
    )

    google_verification = models.CharField(
        "Google Verification",
        max_length=255,
        blank=True
    )

    bing_verification = models.CharField(
        "Bing Verification",
        max_length=255,
        blank=True
    )

    yandex_verification = models.CharField(
        "Yandex Verification",
        max_length=255,
        blank=True
    )

    # ==================================================
    # CUSTOM CODE
    # ==================================================

    custom_css = models.TextField(
        "CSS مخصص",
        blank=True
    )

    custom_js = models.TextField(
        "JavaScript مخصص",
        blank=True
    )

    header_code = models.TextField(
        "كود داخل head",
        blank=True
    )

    footer_code = models.TextField(
        "كود قبل body",
        blank=True
    )

    # ==================================================
    # FOOTER
    # ==================================================

    footer_text_ar = models.TextField(
        "نص الفوتر بالعربية",
        blank=True
    )

    footer_text_fr = models.TextField(
        "نص الفوتر بالفرنسية",
        blank=True
    )

    # ==================================================
    # SYSTEM
    # ==================================================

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
        ("login", "تسجيل الدخول"),
        ("logout", "تسجيل الخروج"),
        ("create", "إضافة"),
        ("update", "تعديل"),
        ("delete", "حذف"),
        ("order", "طلب"),
        ("payment", "دفع"),
        ("security", "عملية أمنية"),
        ("other", "أخرى"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="المستخدم"
    )

    action = models.CharField(
        "العملية",
        max_length=50,
        choices=ACTION_CHOICES
    )

    description = models.TextField(
        "الوصف"
    )

    ip_address = models.GenericIPAddressField(
        "عنوان IP",
        blank=True,
        null=True
    )

    user_agent = models.TextField(
        "المتصفح",
        blank=True
    )

    created_at = models.DateTimeField(
        "التاريخ",
        auto_now_add=True
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "سجل النشاط"
        verbose_name_plural = "سجل النشاط"

    def __str__(self):
        if self.user:
            return f"{self.user.username} - {self.get_action_display()}"
        return self.get_action_display()


# ==================================================
# EXPENSES
# ==================================================

class Expense(models.Model):

    CATEGORY_CHOICES = [
        ("purchase", "شراء منتجات"),
        ("shipping", "شحن"),
        ("marketing", "تسويق"),
        ("salary", "رواتب"),
        ("rent", "إيجار"),
        ("electricity", "كهرباء"),
        ("water", "مياه"),
        ("internet", "إنترنت"),
        ("fuel", "وقود"),
        ("maintenance", "صيانة"),
        ("office", "مستلزمات مكتبية"),
        ("tax", "ضرائب"),
        ("other", "أخرى"),
    ]

    PAYMENT_CHOICES = [
        ("cash", "نقدًا"),
        ("bank", "تحويل بنكي"),
        ("card", "بطاقة بنكية"),
        ("ccp", "CCP"),
        ("baridimob", "BaridiMob"),
        ("edahabia", "Edahabia"),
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
        "الفئة",
        max_length=50,
        choices=CATEGORY_CHOICES,
        default="other"
    )

    payment_method = models.CharField(
        "طريقة الدفع",
        max_length=30,
        choices=PAYMENT_CHOICES,
        default="cash"
    )

    supplier = models.CharField(
        "المورد",
        max_length=200,
        blank=True
    )

    invoice_number = models.CharField(
        "رقم الفاتورة",
        max_length=100,
        blank=True
    )

    description = models.TextField(
        "الوصف",
        blank=True
    )

    attachment = models.FileField(
        "المرفق",
        upload_to="expenses/",
        blank=True,
        null=True
    )

    expense_date = models.DateField(
        "تاريخ المصروف",
        auto_now_add=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["-expense_date"]
        verbose_name = "مصروف"
        verbose_name_plural = "المصاريف"

    def __str__(self):
        return f"{self.title} - {self.amount} DA"
    # ==================================================
# SOCIAL LINKS
# ==================================================

class SocialLink(models.Model):

    PLATFORM_CHOICES = [
        ("facebook", "Facebook"),
        ("instagram", "Instagram"),
        ("x", "X (Twitter)"),
        ("threads", "Threads"),
        ("linkedin", "LinkedIn"),
        ("youtube", "YouTube"),
        ("tiktok", "TikTok"),
        ("telegram", "Telegram"),
        ("whatsapp", "WhatsApp"),
        ("snapchat", "Snapchat"),
        ("pinterest", "Pinterest"),
        ("discord", "Discord"),
        ("reddit", "Reddit"),
        ("tumblr", "Tumblr"),
        ("twitch", "Twitch"),
        ("vimeo", "Vimeo"),
        ("github", "GitHub"),
        ("gitlab", "GitLab"),
        ("behance", "Behance"),
        ("dribbble", "Dribbble"),
        ("medium", "Medium"),
        ("quora", "Quora"),
        ("wechat", "WeChat"),
        ("line", "Line"),
        ("viber", "Viber"),
        ("signal", "Signal"),
        ("messenger", "Messenger"),
        ("flickr", "Flickr"),
        ("soundcloud", "SoundCloud"),
        ("spotify", "Spotify"),
        ("website", "Website"),
        ("other", "Other"),
    ]

    platform = models.CharField(
        "المنصة",
        max_length=50,
        choices=PLATFORM_CHOICES
    )

    title = models.CharField(
        "الاسم الظاهر",
        max_length=100,
        blank=True
    )

    url = models.URLField(
        "الرابط"
    )

    icon = models.CharField(
        "أيقونة Font Awesome",
        max_length=100,
        blank=True,
        help_text="مثال: fa-brands fa-facebook-f"
    )

    color = models.CharField(
        "لون الأيقونة",
        max_length=20,
        blank=True
    )

    order = models.PositiveIntegerField(
        "الترتيب",
        default=0
    )

    active = models.BooleanField(
        "نشط",
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["order", "platform"]
        verbose_name = "وسيلة تواصل"
        verbose_name_plural = "وسائل التواصل"

    def __str__(self):
        return self.title or self.get_platform_display()