from django.shortcuts import render
from products.models import Product, Category


def home(request):

    categories = Category.objects.all()
    products = Product.objects.all()[:8]

    return render(
        request,
        "home/index.html",
        {
            "categories": categories,
            "products": products,
        }
    )


def services(request):

    return render(
        request,
        "core/services.html"
    )


def contact(request):

    return render(
        request,
        "core/contact.html"
    )


def about(request):

    return render(
        request,
        "core/about.html"
    )