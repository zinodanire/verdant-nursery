from django import forms
from django.core.exceptions import ValidationError
from PIL import Image
import os

from products.models import (
    Product,
    Category,
    ProductImage,
    ProductVideo,
    ProductBulkPrice,
)
from django.forms import inlineformset_factory
from .models import SiteSettings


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
                attrs={
                    "class": "form-control"
                }
            ),

            "name_fr": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "image": forms.ClearableFileInput(
                attrs={
                    "class": "form-control"
                }
            ),

        }

    def clean_image(self):

        image = self.cleaned_data.get("image")

        return validate_image(image)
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

            "category": forms.Select(
                attrs={
                    "class": "form-control"
                }
            ),

            "name_ar": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "name_fr": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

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
                attrs={
                    "class": "form-control"
                }
            ),

            "image": forms.ClearableFileInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "stock": forms.NumberInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "minimum_order_quantity": forms.NumberInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "age": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "height": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "origin": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "soil_type": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "climate": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "light": forms.Select(
                attrs={
                    "class": "form-control"
                }
            ),

            "watering": forms.Select(
                attrs={
                    "class": "form-control"
                }
            ),

            "region": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "planting_season": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "growth_rate": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "usage": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "color": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "fragrance": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

        }

    def clean_image(self):

        image = self.cleaned_data.get("image")

        return validate_image(image)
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
            attrs={
                "class": "form-control"
            }
        ),

        "order": forms.NumberInput(
            attrs={
                "class": "form-control"
            }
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
            attrs={
                "class": "form-control"
            }
        ),

        "max_quantity": forms.NumberInput(
            attrs={
                "class": "form-control"
            }
        ),

        "price": forms.NumberInput(
            attrs={
                "class": "form-control"
            }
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

            "logo",
            "favicon",
            "hero_image",

            "phone",
            "whatsapp",
            "email",

            "address",

            "google_maps",

            "facebook",
            "instagram",
            "tiktok",
            "youtube",
            "linkedin",

            "shipping_price",
            "free_shipping_from",
            "minimum_order_price",

            "orders_enabled",
            "show_prices",
            "show_stock",
            "maintenance_mode",

        ]

        widgets = {

            "site_name_ar": forms.TextInput(
                attrs={"class": "border rounded-lg p-3 w-full"}
            ),

            "site_name_fr": forms.TextInput(
                attrs={"class": "border rounded-lg p-3 w-full"}
            ),

            "logo": forms.ClearableFileInput(
                attrs={"class": "border rounded-lg p-3 w-full"}
            ),

            "favicon": forms.ClearableFileInput(
                attrs={"class": "border rounded-lg p-3 w-full"}
            ),

            "hero_image": forms.ClearableFileInput(
                attrs={"class": "border rounded-lg p-3 w-full"}
            ),

            "phone": forms.TextInput(
                attrs={"class": "border rounded-lg p-3 w-full"}
            ),

            "whatsapp": forms.TextInput(
                attrs={"class": "border rounded-lg p-3 w-full"}
            ),

            "email": forms.EmailInput(
                attrs={"class": "border rounded-lg p-3 w-full"}
            ),

            "address": forms.Textarea(
                attrs={
                    "class": "border rounded-lg p-3 w-full",
                    "rows": 3,
                }
            ),

            "google_maps": forms.URLInput(
                attrs={"class": "border rounded-lg p-3 w-full"}
            ),

            "facebook": forms.URLInput(
                attrs={"class": "border rounded-lg p-3 w-full"}
            ),

            "instagram": forms.URLInput(
                attrs={"class": "border rounded-lg p-3 w-full"}
            ),

            "tiktok": forms.URLInput(
                attrs={"class": "border rounded-lg p-3 w-full"}
            ),

            "youtube": forms.URLInput(
                attrs={"class": "border rounded-lg p-3 w-full"}
            ),

            "linkedin": forms.URLInput(
                attrs={"class": "border rounded-lg p-3 w-full"}
            ),

            "shipping_price": forms.NumberInput(
                attrs={"class": "border rounded-lg p-3 w-full"}
            ),

            "free_shipping_from": forms.NumberInput(
                attrs={"class": "border rounded-lg p-3 w-full"}
            ),

            "minimum_order_price": forms.NumberInput(
                attrs={"class": "border rounded-lg p-3 w-full"}
            ),

        }

    def clean_logo(self):
        return validate_image(self.cleaned_data.get("logo"))

    def clean_favicon(self):
        return validate_image(self.cleaned_data.get("favicon"))

    def clean_hero_image(self):
        return validate_image(self.cleaned_data.get("hero_image"))