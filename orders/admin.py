from django.contrib import admin
from .models import (
    Wilaya,
    Commune,
    Order,
    OrderItem,
    CustomRequest,
)


@admin.register(Wilaya)
class WilayaAdmin(admin.ModelAdmin):
    list_display = ("id", "name_ar", "name_fr")
    search_fields = ("name_ar", "name_fr")
    ordering = ("id",)


@admin.register(Commune)
class CommuneAdmin(admin.ModelAdmin):
    list_display = ("id", "name_ar", "name_fr", "wilaya")
    list_filter = ("wilaya",)
    search_fields = ("name_ar", "name_fr")
    ordering = ("wilaya", "name_ar")


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product_name", "quantity", "price", "subtotal")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "tracking_code",
        "customer_name",
        "phone",
        "wilaya",
        "status",
        "total_price",
        "created_at",
    )
    list_filter = ("status", "wilaya", "created_at")
    search_fields = (
        "customer_name",
        "phone",
        "tracking_code",
    )
    readonly_fields = (
        "tracking_code",
        "created_at",
        "updated_at",
    )
    inlines = [OrderItemInline]


@admin.register(CustomRequest)
class CustomRequestAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "tree_name",
        "name",
        "phone",
        "status",
        "created_at",
    )
    list_filter = ("status",)
    search_fields = (
        "tree_name",
        "name",
        "phone",
    )