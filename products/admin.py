from django.contrib import admin
from .models import Product, Category



@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        "name_ar",
        "name_fr",
    )



@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        "name_ar",
        "price",
        "stock",
        "minimum_order_quantity",
        "is_featured",
    )


    list_filter = (
        "category",
        "is_featured",
    )


    search_fields = (
        "name_ar",
        "name_fr",
    )