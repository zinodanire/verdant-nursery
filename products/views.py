from django.shortcuts import render, get_object_or_404

from .models import Product, Category


def product_list(request):

    products = Product.objects.select_related(
        "category"
    ).all()

    categories = Category.objects.all()

    # =========================
    # Search
    # =========================

    q = request.GET.get("q")

    if q:

        products = products.filter(
            name_ar__icontains=q
        )

    # =========================
    # Category
    # =========================

    category = request.GET.get("category")

    if category:

        products = products.filter(
            category_id=category
        )

    # =========================
    # Climate
    # =========================

    climate = request.GET.get("climate")

    if climate:

        products = products.filter(
            climate__icontains=climate
        )

    # =========================
    # Soil
    # =========================

    soil = request.GET.get("soil")

    if soil:

        products = products.filter(
            soil_type__icontains=soil
        )

    # =========================
    # Light
    # =========================

    light = request.GET.get("light")

    if light:

        products = products.filter(
            light=light
        )

    # =========================
    # Watering
    # =========================

    watering = request.GET.get("watering")

    if watering:

        products = products.filter(
            watering=watering
        )

    # =========================
    # Region
    # =========================

    region = request.GET.get("region")

    if region:

        products = products.filter(
            region__icontains=region
        )

    # =========================
    # Sorting
    # =========================

    sort = request.GET.get("sort")

    if sort == "price_low":

        products = products.order_by(
            "price"
        )

    elif sort == "price_high":

        products = products.order_by(
            "-price"
        )

    elif sort == "name":

        products = products.order_by(
            "name_ar"
        )

    else:

        products = products.order_by(
            "-created_at"
        )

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


def product_detail(request, id):

    product = get_object_or_404(

        Product,

        id=id,

    )

    related_products = Product.objects.filter(

        category=product.category

    ).exclude(

        id=product.id

    )[:4]

    context = {

        "product": product,

        "related_products": related_products,

    }

    return render(

        request,

        "products/product_detail.html",

        context,

    )