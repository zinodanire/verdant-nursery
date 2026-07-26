from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.db.models import Q
from django.utils.translation import get_language

from .models import Product, Category


# ==================================================
# PRODUCTS LIST
# ==================================================

def product_list(request):

    language = get_language()

    products = Product.objects.select_related(
        "category"
    ).all()

    categories = Category.objects.all()

    # =====================
    # SEARCH
    # =====================

    q = request.GET.get("q")

    if q:

        if language == "fr":

            products = products.filter(
                Q(name_fr__icontains=q) |
                Q(description_fr__icontains=q)
            )

        else:

            products = products.filter(
                Q(name_ar__icontains=q) |
                Q(description_ar__icontains=q)
            )

    # =====================
    # CATEGORY
    # =====================

    category = request.GET.get("category")

    if category:
        products = products.filter(
            category_id=category
        )

    # =====================
    # CLIMATE
    # =====================

    climate = request.GET.get("climate")

    if climate:
        products = products.filter(
            climate__icontains=climate
        )

    # =====================
    # SOIL
    # =====================

    soil = request.GET.get("soil")

    if soil:
        products = products.filter(
            soil_type__icontains=soil
        )

    # =====================
    # LIGHT
    # =====================

    light = request.GET.get("light")

    if light:
        products = products.filter(
            light=light
        )

    # =====================
    # WATERING
    # =====================

    watering = request.GET.get("watering")

    if watering:
        products = products.filter(
            watering=watering
        )

    # =====================
    # REGION
    # =====================

    region = request.GET.get("region")

    if region:
        products = products.filter(
            region__icontains=region
        )

    # =====================
    # SORT
    # =====================

    sort = request.GET.get("sort")

    if sort == "price_low":

        products = products.order_by("price")

    elif sort == "price_high":

        products = products.order_by("-price")

    elif sort == "name":

        if language == "fr":
            products = products.order_by("name_fr")
        else:
            products = products.order_by("name_ar")

    else:

        products = products.order_by("-created_at")

    context = {
        "products": products,
        "categories": categories,
        "products_count": products.count(),
    }

    return render(
        request,
        "products/index.html",
        context,
    )


# ==================================================
# PRODUCT DETAIL
# ==================================================

def product_detail(request, id):

    product = get_object_or_404(

        Product.objects.select_related(
            "category"
        ).prefetch_related(
            "gallery",
            "bulk_prices",
        ),

        id=id,

    )

    gallery = product.gallery.all()

    bulk_prices = product.bulk_prices.all()

    video = getattr(product, "video", None)

    related_products = (
        Product.objects.filter(
            category=product.category
        )
        .exclude(
            id=product.id
        )[:4]
    )

    context = {
        "product": product,
        "gallery": gallery,
        "bulk_prices": bulk_prices,
        "video": video,
        "related_products": related_products,
    }

    return render(
        request,
        "products/product_detail.html",
        context,
    )


# ==================================================
# AJAX PRICE
# ==================================================

def get_product_price(request, id):

    product = get_object_or_404(
        Product,
        id=id
    )

    quantity = int(
        request.GET.get(
            "quantity",
            1
        )
    )

    price = product.get_price_by_quantity(
        quantity
    )

    return JsonResponse({
        "price": str(price)
    })