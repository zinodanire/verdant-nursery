from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse

from cart.models import Cart

from .models import Order, OrderItem, Wilaya, Commune



def checkout(request):

    if not request.session.session_key:
        return redirect("cart")


    try:

        cart = Cart.objects.get(
            session_key=request.session.session_key
        )

    except Cart.DoesNotExist:

        return redirect("cart")



    items = cart.items.all()



    if not items.exists():

        return redirect("cart")



    total = sum(
        item.total_price()
        for item in items
    )



    if request.method == "POST":


        wilaya = get_object_or_404(
            Wilaya,
            id=request.POST.get("wilaya")
        )


        commune = get_object_or_404(
            Commune,
            id=request.POST.get("commune")
        )



        order = Order.objects.create(

            customer_name=request.POST.get(
                "customer_name"
            ),


            phone=request.POST.get(
                "phone"
            ),


            # تخزين العلاقات
            wilaya=wilaya,


            commune=commune,



            address=request.POST.get(
                "address"
            ),



            notes=request.POST.get(
                "notes"
            ),



            total_price=total,

        )




        for item in items:


            OrderItem.objects.create(

                order=order,


                product_name=item.product.name_ar,


                quantity=item.quantity,


                price=item.product.price,


                subtotal=item.total_price(),

            )



        items.delete()



        return redirect(
            "order_success",
            order_id=order.id
        )






    return render(

        request,


        "orders/checkout.html",


        {

            "items": items,


            "total": total,


            "wilayas": Wilaya.objects.all().order_by(
                "name"
            ),

        },

    )








def get_communes(request):


    wilaya_id = request.GET.get(
        "wilaya"
    )



    communes = Commune.objects.filter(

        wilaya_id=wilaya_id

    ).order_by(
        "name"
    )



    data = []


    for commune in communes:


        data.append({

            "id": commune.id,

            "name": commune.name

        })



    return JsonResponse(
        data,
        safe=False
    )









def order_success(request, order_id):


    order = get_object_or_404(

        Order,

        id=order_id

    )



    return render(

        request,


        "orders/success.html",


        {

            "order": order

        }

    )