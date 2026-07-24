from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.http import JsonResponse

from django.contrib import messages

from django.contrib.auth.decorators import login_required

from django_ratelimit.decorators import ratelimit

from django.db import transaction

from cart.models import Cart

from .models import (
    Order,
    OrderItem,
    Wilaya,
    Commune,
    CustomRequest
)

from .forms import CustomRequestForm



# ==================================================
# CHECKOUT
# ==================================================

@ratelimit(
    key="ip",
    rate="5/m",
    method="POST",
    block=True
)
def checkout(request):


    if not request.session.session_key:
        request.session.create()



    cart = Cart.objects.filter(
        session_key=request.session.session_key
    ).first()



    if not cart:

        return redirect(
            "cart:cart_detail"
        )



    items = cart.items.select_related(
        "product"
    ).all()



    if not items.exists():

        return redirect(
            "cart:cart_detail"
        )



    total = sum(
        item.total_price()
        for item in items
    )



    if request.method == "POST":


        customer_name = request.POST.get(
            "customer_name"
        )


        phone = request.POST.get(
            "phone"
        )


        address = request.POST.get(
            "address"
        )


        # ==============================
        # حماية البيانات
        # ==============================

        if not customer_name or not phone or not address:

            messages.error(
                request,
                "يرجى ملء جميع المعلومات المطلوبة."
            )

            return redirect(
                "orders:checkout"
            )



        wilaya = get_object_or_404(
            Wilaya,
            id=request.POST.get("wilaya")
        )



        commune = get_object_or_404(
            Commune,
            id=request.POST.get("commune")
        )



        # ==============================
        # إنشاء الطلب بشكل آمن
        # ==============================

        with transaction.atomic():


            order = Order.objects.create(

                user=request.user
                if request.user.is_authenticated
                else None,


                customer_name=customer_name,


                phone=phone,


                wilaya=wilaya,


                commune=commune,


                address=address,


                notes=request.POST.get(
                    "notes"
                ),


                total_price=total,


                # مستقبلاً يمكن إضافة:
                # ip_address=request.META.get("REMOTE_ADDR")

            )



            for item in items:


                OrderItem.objects.create(

                    order=order,


                    product_name=item.product.name_ar,


                    quantity=item.quantity,


                    price=item.product.price,


                    subtotal=item.total_price()

                )



            items.delete()



        # ==============================
        # حماية الزبون غير المسجل
        # ==============================

        request.session[
            "last_order_id"
        ] = order.id



        messages.success(
            request,
            "تم إرسال طلبك بنجاح."
        )



        return redirect(

            "orders:order_success",

            order_id=order.id

        )




    return render(

        request,

        "orders/checkout.html",

        {

            "items":items,


            "total":total,


            "wilayas":
                Wilaya.objects.all().order_by(
                    "name"
                )

        }

    )





# ==================================================
# COMMUNES AJAX
# ==================================================

def get_communes(request):


    wilaya_id = request.GET.get(
        "wilaya"
    )



    communes = Commune.objects.filter(
        wilaya_id=wilaya_id
    ).order_by(
        "name"
    )



    data = [

        {
            "id": commune.id,

            "name": commune.name
        }

        for commune in communes

    ]



    return JsonResponse(
        data,
        safe=False
    )





# ==================================================
# ORDER SUCCESS
# ==================================================

def order_success(request, order_id):


    order = get_object_or_404(
        Order,
        id=order_id
    )



    # ==============================
    # حماية الطلب
    # ==============================


    if request.user.is_authenticated:



        if order.user != request.user:


            messages.error(

                request,

                "ليس لديك صلاحية مشاهدة هذا الطلب."

            )


            return redirect(
                "home"
            )



    else:


        last_order = request.session.get(
            "last_order_id"
        )



        if last_order != order.id:


            messages.error(

                request,

                "طلب غير صالح."

            )


            return redirect(
                "home"
            )




    return render(

        request,

        "orders/success.html",

        {
            "order":order
        }

    )





# ==================================================
# USER ORDERS
# ==================================================

@login_required
def my_orders(request):


    orders = Order.objects.filter(
        user=request.user
    ).select_related(
        "wilaya",
        "commune"
    ).order_by(
        "-created_at"
    )



    return render(

        request,

        "orders/my_orders.html",

        {
            "orders":orders
        }

    )





# ==================================================
# CUSTOM REQUEST
# ==================================================
# ==================================================
# CUSTOM REQUEST
# ==================================================

@ratelimit(
    key="ip",
    rate="3/m",
    method="POST",
    block=True
)
def custom_request(request):

    if request.method == "POST":

        form = CustomRequestForm(request.POST)

        if form.is_valid():

            custom_request = form.save(commit=False)

            # المستخدم
            if request.user.is_authenticated:
                custom_request.user = request.user

            # عنوان الـ IP
            custom_request.ip_address = request.META.get(
                "REMOTE_ADDR"
            )

            # معلومات المتصفح
            custom_request.user_agent = request.META.get(
                "HTTP_USER_AGENT",
                ""
            )

            custom_request.save()

            messages.success(
                request,
                "تم إرسال طلبك بنجاح، وسنتواصل معك قريباً."
            )

            return redirect(
                "orders:custom_request_success"
            )

    else:

        form = CustomRequestForm()

    return render(
        request,
        "orders/custom_request.html",
        {
            "form": form
        }
    )


# ==================================================
# CUSTOM REQUEST SUCCESS
# ==================================================

def custom_request_success(request):


    return render(

        request,

        "orders/custom_success.html"

    )