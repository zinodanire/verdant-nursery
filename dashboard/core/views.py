from django.shortcuts import render, redirect
from django.contrib import messages

from products.models import Product, Category
from orders.models import Wilaya
from .forms import ContactForm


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

    wilayas = Wilaya.objects.all()

    if request.method == "POST":

        form = ContactForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "تم إرسال رسالتك بنجاح."
            )
            return redirect("contact")

    else:

        form = ContactForm()

    return render(
        request,
        "core/contact.html",
        {
            "form": form,
            "wilayas": wilayas,
        }
    )


def about(request):

    return render(
        request,
        "core/about.html"
    )