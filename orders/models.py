from django.db import models
from django.conf import settings
import uuid
# ==================================================
# WILAYA
# ==================================================

class Wilaya(models.Model):

    name_ar = models.CharField(
        max_length=100,
        default=""
    )

    name_fr = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        default=""
    )


    def __str__(self):
        return self.name_ar



# ==================================================
# COMMUNE
# ==================================================

class Commune(models.Model):

    wilaya = models.ForeignKey(
        Wilaya,
        on_delete=models.CASCADE,
        related_name="communes"
    )


    name_ar = models.CharField(
        max_length=100,
        default=""
    )


    name_fr = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        default=""
    )


    def __str__(self):
        return self.name_ar



# ==================================================
# ORDER
# ==================================================

class Order(models.Model):


    STATUS_CHOICES = [

        ("pending", "قيد المراجعة"),
        ("confirmed", "تم التأكيد"),
        ("shipping", "جاري التوصيل"),
        ("completed", "مكتمل"),
        ("cancelled", "ملغاة"),

    ]



    # USER

    user = models.ForeignKey(

        settings.AUTH_USER_MODEL,

        on_delete=models.SET_NULL,

        null=True,

        blank=True,

        related_name="orders"

    )



    # TRACKING

    tracking_code = models.CharField(

        max_length=20,

        unique=True,

        editable=False,

        null=True,

        blank=True

    )



    # CUSTOMER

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



    # PAYMENT

    total_price = models.DecimalField(

        max_digits=12,

        decimal_places=2,

        default=0

    )



    # STATUS

    status = models.CharField(

        max_length=20,

        choices=STATUS_CHOICES,

        default="pending"

    )



    # SECURITY

    ip_address = models.GenericIPAddressField(

        null=True,

        blank=True

    )


    user_agent = models.TextField(

        blank=True,

        null=True

    )


    is_suspicious = models.BooleanField(

        default=False

    )


    fraud_reason = models.TextField(

        blank=True,

        null=True

    )



    confirmed_at = models.DateTimeField(

        null=True,

        blank=True

    )



    created_at = models.DateTimeField(

        auto_now_add=True

    )



    updated_at = models.DateTimeField(

        auto_now=True

    )




    class Meta:

        ordering = [

            "-created_at"

        ]




    # إنشاء كود التتبع

    def save(self, *args, **kwargs):


        if not self.tracking_code:


            while True:


                code = (

                    "ATL-"

                    +

                    uuid.uuid4()
                    .hex[:8]
                    .upper()

                )


                if not Order.objects.filter(
                    tracking_code=code
                ).exists():

                    self.tracking_code = code

                    break



        super().save(
            *args,
            **kwargs
        )




    def calculate_total(self):

        return sum(

            item.subtotal

            for item in self.items.all()

        )




    def mark_suspicious(self, reason):

        self.is_suspicious = True

        self.fraud_reason = reason


        self.save(

            update_fields=[

                "is_suspicious",

                "fraud_reason"

            ]

        )




    def __str__(self):

        return f"#{self.id} - {self.customer_name}"







# ==================================================
# ORDER ITEM
# ==================================================

class OrderItem(models.Model):


    order = models.ForeignKey(

        Order,

        on_delete=models.CASCADE,

        related_name="items"

    )



    product_name = models.CharField(

        max_length=200

    )



    quantity = models.PositiveIntegerField(

        default=1

    )





    price = models.DecimalField(

        max_digits=12,

        decimal_places=2

    )



    subtotal = models.DecimalField(

        max_digits=12,

        decimal_places=2

    )



    created_at = models.DateTimeField(

    auto_now_add=True,

    null=True,

    blank=True

)



    def __str__(self):

        return self.product_name







# ==================================================
# CUSTOM REQUEST
# ==================================================

class CustomRequest(models.Model):


    STATUS_CHOICES = [

        ("pending", "قيد المراجعة"),

        ("contacted", "تم التواصل"),

        ("available", "متوفر"),

        ("closed", "مغلق"),

    ]



    user = models.ForeignKey(

        settings.AUTH_USER_MODEL,

        on_delete=models.SET_NULL,

        null=True,

        blank=True,

        related_name="custom_requests"

    )



    name = models.CharField(

        max_length=100

    )



    phone = models.CharField(

        max_length=20

    )



    email = models.EmailField(

        blank=True,

        null=True

    )



    tree_name = models.CharField(

        max_length=200

    )



    quantity = models.PositiveIntegerField(

        default=1

    )

    image = models.ImageField(

     upload_to="custom_requests/",

     blank=True,

     null=True

    )


    description = models.TextField(

        blank=True

    )



    status = models.CharField(

        max_length=50,

        choices=STATUS_CHOICES,

        default="pending"

    )



    # SECURITY

    ip_address = models.GenericIPAddressField(

        null=True,

        blank=True

    )



    user_agent = models.TextField(

        blank=True,

        null=True

    )



    is_suspicious = models.BooleanField(

        default=False

    )



    fraud_reason = models.TextField(

        blank=True,

        null=True

    )



    created_at = models.DateTimeField(

    auto_now_add=True,

    null=True,

    blank=True

)



    def __str__(self):

        return self.tree_name