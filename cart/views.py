from django.shortcuts import render, redirect, get_object_or_404

from products.models import Product
from .models import Cart, CartItem


def add_to_cart(request, product_id):
    product = get_object_or_404(
        Product,
        id=product_id,
    )

    quantity = int(
        request.POST.get(
            "quantity",
            product.minimum_order_quantity,
        )
    )

    if quantity < product.minimum_order_quantity:
        quantity = product.minimum_order_quantity

    if quantity > product.stock:
        quantity = product.stock

    if not request.session.session_key:
        request.session.create()

    cart, created = Cart.objects.get_or_create(
        session_key=request.session.session_key
    )

    item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
    )

    if created:
        item.quantity = quantity
    else:
        item.quantity += quantity

    if item.quantity > product.stock:
        item.quantity = product.stock

    item.save()

    return redirect("cart:cart_detail")


def cart_detail(request):
    if not request.session.session_key:
        request.session.create()

    cart, created = Cart.objects.get_or_create(
        session_key=request.session.session_key
    )

    items = cart.items.all()

    total = sum(
        item.total_price()
        for item in items
    )

    return render(
        request,
        "cart/cart.html",
        {
            "items": items,
            "total": total,
        },
    )


def update_cart(request, item_id):
    item = get_object_or_404(
        CartItem,
        id=item_id,
    )

    quantity = int(
        request.POST.get("quantity")
    )

    product = item.product

    if quantity < product.minimum_order_quantity:
        quantity = product.minimum_order_quantity

    if quantity > product.stock:
        quantity = product.stock

    item.quantity = quantity
    item.save()

    return redirect("cart:cart_detail")


def remove_from_cart(request, item_id):
    item = get_object_or_404(
        CartItem,
        id=item_id,
    )

    item.delete()

    return redirect("cart:cart_detail")