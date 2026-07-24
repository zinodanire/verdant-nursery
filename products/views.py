from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse

from .models import Product, Category


# ==================================================
# PRODUCTS LIST
# ==================================================

def product_list(request):

    products = Product.objects.select_related(
        "category"
    ).all()

    categories = Category.objects.all()

    q = request.GET.get("q")

    if q:
        products = products.filter(
            name_ar__icontains=q
        )

    category = request.GET.get("category")

    if category:
        products = products.filter(
            category_id=category
        )

    climate = request.GET.get("climate")

    if climate:
        products = products.filter(
            climate__icontains=climate
        )

    soil = request.GET.get("soil")

    if soil:
        products = products.filter(
            soil_type__icontains=soil
        )

    light = request.GET.get("light")

    if light:
        products = products.filter(
            light=light
        )

    watering = request.GET.get("watering")

    if watering:
        products = products.filter(
            watering=watering
        )

    region = request.GET.get("region")

    if region:
        products = products.filter(
            region__icontains=region
        )

    sort = request.GET.get("sort")

    if sort == "price_low":

        products = products.order_by("price")

    elif sort == "price_high":

        products = products.order_by("-price")

    elif sort == "name":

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