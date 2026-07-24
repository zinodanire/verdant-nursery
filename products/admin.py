from django.contrib import admin

from .models import (
    Category,
    Product,
    ProductBulkPrice,
    ProductImage,
    ProductVideo,
)


# ==================================================
# CATEGORY ADMIN
# ==================================================

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        "name_ar",
        "name_fr",
    )

    search_fields = (
        "name_ar",
        "name_fr",
    )


# ==================================================
# BULK PRICE INLINE
# ==================================================

class ProductBulkPriceInline(admin.TabularInline):

    model = ProductBulkPrice

    extra = 1

    min_num = 0

    fields = (
        "min_quantity",
        "max_quantity",
        "price",
    )


# ==================================================
# PRODUCT IMAGE INLINE
# ==================================================

class ProductImageInline(admin.TabularInline):

    model = ProductImage

    extra = 5

    max_num = 5

    fields = (
        "image",
        "order",
    )


# ==================================================
# PRODUCT VIDEO INLINE
# ==================================================

class ProductVideoInline(admin.StackedInline):

    model = ProductVideo

    extra = 0

    max_num = 1

    fields = (
        "video",
    )


# ==================================================
# PRODUCT ADMIN
# ==================================================

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        "name_ar",
        "category",
        "price",
        "stock",
        "minimum_order_quantity",
        "is_featured",
        "best_seller",
        "is_new",
    )

    list_filter = (
        "category",
        "is_featured",
        "best_seller",
        "is_new",
        "evergreen",
        "fruiting",
        "fragrance",
    )

    search_fields = (
        "name_ar",
        "name_fr",
        "description_ar",
        "description_fr",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    list_per_page = 25

    save_on_top = True

    inlines = [
        ProductBulkPriceInline,
        ProductImageInline,
        ProductVideoInline,
    ]

    fieldsets = (

        (
            "المعلومات الأساسية",
            {
                "fields": (
                    "category",
                    "name_ar",
                    "name_fr",
                    "description_ar",
                    "description_fr",
                    "price",
                    "image",
                    "stock",
                    "minimum_order_quantity",
                )
            },
        ),

        (
            "معلومات الشجرة",
            {
                "fields": (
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
                )
            },
        ),

        (
            "الخصائص",
            {
                "fields": (
                    "fragrance",
                    "evergreen",
                    "fruiting",
                )
            },
        ),

        (
            "خيارات العرض",
            {
                "fields": (
                    "is_featured",
                    "best_seller",
                    "is_new",
                )
            },
        ),

        (
            "التواريخ",
            {
                "classes": ("collapse",),
                "fields": (
                    "created_at",
                    "updated_at",
                ),
            },
        ),
    )