from django import forms
from django.core.exceptions import ValidationError
from django.forms import inlineformset_factory
from PIL import Image
import os

from products.models import (
    Product,
    Category,
    ProductImage,
    ProductVideo,
    ProductBulkPrice,
)
from django.forms import modelformset_factory

from .models import (
    SiteSettings,
    SocialLink,
)


# ==========================================================
# IMAGE VALIDATION
# ==========================================================

MAX_IMAGE_SIZE = 5 * 1024 * 1024  # 5 MB

ALLOWED_EXTENSIONS = [
    ".jpg",
    ".jpeg",
    ".png",
    ".webp",
]


def validate_image(image):

    if not image:
        return image

    extension = os.path.splitext(image.name)[1].lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise ValidationError(
            "يسمح فقط برفع صور JPG أو JPEG أو PNG أو WEBP."
        )

    if image.size > MAX_IMAGE_SIZE:
        raise ValidationError(
            "حجم الصورة يجب ألا يتجاوز 5MB."
        )

    try:
        img = Image.open(image)
        img.verify()
    except Exception:
        raise ValidationError(
            "الصورة المرفوعة غير صالحة."
        )

    image.seek(0)

    return image


# ==========================================================
# CATEGORY FORM
# ==========================================================

class CategoryForm(forms.ModelForm):

    class Meta:

        model = Category

        fields = [
            "name_ar",
            "name_fr",
            "image",
        ]

        widgets = {

            "name_ar": forms.TextInput(
                attrs={"class": "form-control"}
            ),

            "name_fr": forms.TextInput(
                attrs={"class": "form-control"}
            ),

            "image": forms.ClearableFileInput(
                attrs={"class": "form-control"}
            ),

        }

    def clean_image(self):

        return validate_image(
            self.cleaned_data.get("image")
        )
        # ==========================================================
# PRODUCT FORM
# ==========================================================

class ProductForm(forms.ModelForm):

    class Meta:

        model = Product

        fields = [

            "category",

            "name_ar",
            "name_fr",

            "description_ar",
            "description_fr",

            "price",

            "image",

            "stock",

            "minimum_order_quantity",

            "age",
            "height",
            "origin",
            "soil_type",
            "climate",

            "light",

            "watering",

            "region",

            "planting_season",

            "growth_rate",

            "usage",

            "color",

            "fragrance",

            "evergreen",

            "fruiting",

            "is_featured",

            "is_new",

            "best_seller",

        ]

        widgets = {

            "category": forms.Select(attrs={"class": "form-control"}),

            "name_ar": forms.TextInput(attrs={"class": "form-control"}),

            "name_fr": forms.TextInput(attrs={"class": "form-control"}),

            "description_ar": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 5,
                }
            ),

            "description_fr": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 5,
                }
            ),

            "price": forms.NumberInput(
                attrs={"class": "form-control"}
            ),

            "image": forms.ClearableFileInput(
                attrs={"class": "form-control"}
            ),

            "stock": forms.NumberInput(
                attrs={"class": "form-control"}
            ),

            "minimum_order_quantity": forms.NumberInput(
                attrs={"class": "form-control"}
            ),

            "age": forms.TextInput(attrs={"class": "form-control"}),

            "height": forms.TextInput(attrs={"class": "form-control"}),

            "origin": forms.TextInput(attrs={"class": "form-control"}),

            "soil_type": forms.TextInput(attrs={"class": "form-control"}),

            "climate": forms.TextInput(attrs={"class": "form-control"}),

            "light": forms.Select(attrs={"class": "form-control"}),

            "watering": forms.Select(attrs={"class": "form-control"}),

            "region": forms.TextInput(attrs={"class": "form-control"}),

            "planting_season": forms.TextInput(attrs={"class": "form-control"}),

            "growth_rate": forms.TextInput(attrs={"class": "form-control"}),

            "usage": forms.TextInput(attrs={"class": "form-control"}),

            "color": forms.TextInput(attrs={"class": "form-control"}),

            "fragrance": forms.TextInput(attrs={"class": "form-control"}),

        }

    def clean_image(self):

        return validate_image(
            self.cleaned_data.get("image")
        )


# ==========================================================
# PRODUCT VIDEO FORM
# ==========================================================

class ProductVideoForm(forms.ModelForm):

    class Meta:

        model = ProductVideo

        fields = [
            "video",
        ]

        widgets = {

            "video": forms.ClearableFileInput(
                attrs={
                    "class": "form-control"
                }
            ),

        }
        # ==========================================================
# PRODUCT IMAGE FORMSET
# ==========================================================

ProductImageFormSet = inlineformset_factory(

    Product,

    ProductImage,

    fields=[
        "image",
        "order",
    ],

    extra=5,
    max_num=5,
    can_delete=True,

    widgets={

        "image": forms.ClearableFileInput(
            attrs={"class": "form-control"}
        ),

        "order": forms.NumberInput(
            attrs={"class": "form-control"}
        ),

    }

)


# ==========================================================
# BULK PRICE FORMSET
# ==========================================================

ProductBulkPriceFormSet = inlineformset_factory(

    Product,

    ProductBulkPrice,

    fields=[
        "min_quantity",
        "max_quantity",
        "price",
    ],

    extra=5,
    can_delete=True,

    widgets={

        "min_quantity": forms.NumberInput(
            attrs={"class": "form-control"}
        ),

        "max_quantity": forms.NumberInput(
            attrs={"class": "form-control"}
        ),

        "price": forms.NumberInput(
            attrs={"class": "form-control"}
        ),

    }

)


# ==========================================================
# SITE SETTINGS FORM
# ==========================================================

class SiteSettingsForm(forms.ModelForm):

    class Meta:

        model = SiteSettings

        fields = [

            "site_name_ar",
            "site_name_fr",

            "site_description_ar",
            "site_description_fr",

            "logo",
            "favicon",
            "hero_image",

            "phone",
            "phone2",

            "whatsapp",
            "whatsapp_link",

            "email",
            "email2",

            "website",

            "address",
            "postal_code",
            "city",
            "state",
            "country",

            "google_maps",
            "google_business",

            "shipping_price",
            "free_shipping_from",
            "minimum_order_price",
            "estimated_delivery_days",
            "currency",

            "orders_enabled",
            "show_prices",
            "show_stock",
            "maintenance_mode",

            "allow_guest_checkout",
            "enable_reviews",
            "enable_wishlist",
            "enable_compare",

        ]

        widgets = {

            "site_name_ar": forms.TextInput(attrs={"class": "form-control"}),
            "site_name_fr": forms.TextInput(attrs={"class": "form-control"}),

            "site_description_ar": forms.Textarea(
                attrs={"class": "form-control", "rows": 4}
            ),

            "site_description_fr": forms.Textarea(
                attrs={"class": "form-control", "rows": 4}
            ),

            "logo": forms.ClearableFileInput(
                attrs={"class": "form-control"}
            ),

            "favicon": forms.ClearableFileInput(
                attrs={"class": "form-control"}
            ),

            "hero_image": forms.ClearableFileInput(
                attrs={"class": "form-control"}
            ),

            "phone": forms.TextInput(attrs={"class": "form-control"}),
            "phone2": forms.TextInput(attrs={"class": "form-control"}),

            "whatsapp": forms.TextInput(attrs={"class": "form-control"}),

            "whatsapp_link": forms.URLInput(attrs={"class": "form-control"}),

            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "email2": forms.EmailInput(attrs={"class": "form-control"}),

            "website": forms.URLInput(attrs={"class": "form-control"}),

            "address": forms.Textarea(
                attrs={"class": "form-control", "rows": 3}
            ),

            "postal_code": forms.TextInput(attrs={"class": "form-control"}),
            "city": forms.TextInput(attrs={"class": "form-control"}),
            "state": forms.TextInput(attrs={"class": "form-control"}),
            "country": forms.TextInput(attrs={"class": "form-control"}),

            "google_maps": forms.URLInput(attrs={"class": "form-control"}),

            "google_business": forms.URLInput(attrs={"class": "form-control"}),

            "shipping_price": forms.NumberInput(attrs={"class": "form-control"}),

            "free_shipping_from": forms.NumberInput(attrs={"class": "form-control"}),

            "minimum_order_price": forms.NumberInput(attrs={"class": "form-control"}),

            "estimated_delivery_days": forms.NumberInput(
                attrs={"class": "form-control"}
            ),

            "currency": forms.TextInput(attrs={"class": "form-control"}),

        }

    def clean_logo(self):
        return validate_image(self.cleaned_data.get("logo"))

    def clean_favicon(self):
        return validate_image(self.cleaned_data.get("favicon"))

    def clean_hero_image(self):
        return validate_image(self.cleaned_data.get("hero_image"))
    # ==========================================================
# SOCIAL LINK FORM
# ==========================================================

class SocialLinkForm(forms.ModelForm):

    class Meta:

        model = SocialLink

        fields = [

            "platform",

            "url",

            "icon",

            "order",

            "active",

        ]

        widgets = {

            "platform": forms.Select(
                attrs={
                    "class": "form-control"
                }
            ),


            "url": forms.URLInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "https://..."
                }
            ),


            "icon": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "fa-brands fa-facebook-f"
                }
            ),


            "order": forms.NumberInput(
                attrs={
                    "class": "form-control"
                }
            ),


            "active": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input"
                }
            ),

        }



SocialLinkFormSet = modelformset_factory(
    SocialLink,
    form=SocialLinkForm,
    extra=5,
    can_delete=True
)
