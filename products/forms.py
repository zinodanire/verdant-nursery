from django import forms
from .models import Product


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
            "is_featured",
        ]