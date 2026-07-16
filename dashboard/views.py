from functools import wraps

from django.shortcuts import (
    render,
    get_object_or_404,
    redirect,
)

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.contrib import messages

from products.models import (
    Product,
    Category,
)

from orders.models import Order

from .forms import (
    ProductForm,
    SiteSettingsForm,
)

from .models import SiteSettings


# ==================================================
# SELLER PERMISSION
# ==================================================

def seller_required(view_func):

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if not request.user.is_superuser:
            raise PermissionDenied

        return view_func(request, *args, **kwargs)

    return wrapper


# ==================================================
# DASHBOARD HOME
# ==================================================

@login_required(login_url="login")
@seller_required
def dashboard_home(request):

    products_count = Product.objects.count()

    orders_count = Order.objects.count()

    total_sales = sum(
        order.total_price
        for order in Order.objects.all()
    )

    latest_orders = Order.objects.order_by(
        "-created_at"
    )[:5]

    return render(
        request,
        "dashboard/index.html",
        {
            "products_count": products_count,
            "orders_count": orders_count,
            "total_sales": total_sales,
            "latest_orders": latest_orders,
        }
    )


# ==================================================
# ORDERS LIST
# ==================================================

@login_required(login_url="login")
@seller_required
def orders_list(request):

    orders = Order.objects.order_by(
        "-created_at"
    )

    search = request.GET.get("search")

    if search:
        orders = orders.filter(
            customer_name__icontains=search
        )

    if request.method == "POST":

        order = get_object_or_404(
            Order,
            id=request.POST.get("order_id")
        )

        order.status = request.POST.get("status")

        order.save()

        messages.success(
            request,
            "تم تحديث حالة الطلب بنجاح."
        )

        return redirect(
            "dashboard_orders"
        )

    stats = {

        "pending": Order.objects.filter(
            status="pending"
        ).count(),

        "confirmed": Order.objects.filter(
            status="confirmed"
        ).count(),

        "cancelled": Order.objects.filter(
            status="cancelled"
        ).count(),

        "total": Order.objects.count(),

    }

    return render(
        request,
        "dashboard/orders.html",
        {
            "orders": orders,
            "stats": stats,
        }
    )
    # ==================================================
# ORDER DETAIL
# ==================================================

@login_required(login_url="login")
@seller_required
def order_detail(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id
    )

    return render(
        request,
        "dashboard/order_detail.html",
        {
            "order": order
        }
    )


# ==================================================
# PRINT ORDER
# ==================================================

@login_required(login_url="login")
@seller_required
def print_order(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id
    )

    return render(
        request,
        "dashboard/print_order.html",
        {
            "order": order
        }
    )


# ==================================================
# PRODUCTS LIST
# ==================================================

@login_required(login_url="login")
@seller_required
def products_list(request):

    products = Product.objects.all()

    search = request.GET.get("search")

    if search:

        products = products.filter(
            name_ar__icontains=search
        )

    return render(
        request,
        "dashboard/products.html",
        {
            "products": products
        }
    )
    # ==================================================
# CREATE PRODUCT
# ==================================================

@login_required(login_url="login")
@seller_required
def product_create(request):

    if request.method == "POST":

        form = ProductForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "تمت إضافة المنتج بنجاح."
            )

            return redirect(
                "dashboard_products"
            )

    else:

        form = ProductForm()

    return render(
        request,
        "dashboard/product_create.html",
        {
            "form": form
        }
    )


# ==================================================
# UPDATE PRODUCT
# ==================================================

@login_required(login_url="login")
@seller_required
def product_update(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id
    )

    if request.method == "POST":

        form = ProductForm(
            request.POST,
            request.FILES,
            instance=product
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "تم تعديل المنتج بنجاح."
            )

            return redirect(
                "dashboard_products"
            )

    else:

        form = ProductForm(
            instance=product
        )

    return render(
        request,
        "dashboard/product_create.html",
        {
            "form": form,
            "edit": True
        }
    )


# ==================================================
# DELETE PRODUCT
# ==================================================

@login_required(login_url="login")
@seller_required
def product_delete(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id
    )

    if request.method == "POST":

        product.delete()

        messages.success(
            request,
            "تم حذف المنتج بنجاح."
        )

        return redirect(
            "dashboard_products"
        )

    return render(
        request,
        "dashboard/product_delete.html",
        {
            "product": product
        }
    )
    # ==================================================
# CATEGORIES
# ==================================================

@login_required(login_url="login")
@seller_required
def categories_list(request):

    categories = Category.objects.all().order_by("id")

    search = request.GET.get("search")

    if search:

        categories = categories.filter(
            name_ar__icontains=search
        )

    return render(
        request,
        "dashboard/categories.html",
        {
            "categories": categories
        }
    )


@login_required(login_url="login")
@seller_required
def category_create(request):

    if request.method == "POST":

        Category.objects.create(
            name_ar=request.POST.get("name_ar"),
            name_fr=request.POST.get("name_fr"),
            image=request.FILES.get("image")
        )

        return redirect("dashboard_categories")

    return render(
        request,
        "dashboard/category_create.html"
    )

    

@login_required(login_url="login")
@seller_required
def category_delete(request, category_id):

    category = get_object_or_404(
        Category,
        id=category_id
    )

    if request.method == "POST":

        category.delete()

        messages.success(
            request,
            "تم حذف القسم بنجاح."
        )

        return redirect(
            "dashboard_categories"
        )

    return render(
        request,
        "dashboard/category_delete.html",
        {
            "category": category
        }
    )
    # ==================================================
# STATISTICS
# ==================================================

@login_required(login_url="login")
@seller_required
def statistics_view(request):

    total_orders = Order.objects.count()

    total_sales = sum(
        order.total_price
        for order in Order.objects.all()
    )

    pending_orders = Order.objects.filter(
        status="pending"
    ).count()

    confirmed_orders = Order.objects.filter(
        status="confirmed"
    ).count()

    cancelled_orders = Order.objects.filter(
        status="cancelled"
    ).count()

    return render(
        request,
        "dashboard/statistics.html",
        {
            "total_orders": total_orders,
            "total_sales": total_sales,
            "pending_orders": pending_orders,
            "confirmed_orders": confirmed_orders,
            "cancelled_orders": cancelled_orders,
        }
    )
    # ==================================================
# SETTINGS
# ==================================================

@login_required(login_url="login")
@seller_required
def settings_view(request):

    settings, created = SiteSettings.objects.get_or_create(
        id=1
    )

    if request.method == "POST":

        form = SiteSettingsForm(
            request.POST,
            request.FILES,
            instance=settings
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "تم حفظ إعدادات الموقع بنجاح."
            )

            return redirect(
                "dashboard_settings"
            )

    else:

        form = SiteSettingsForm(
            instance=settings
        )

    return render(
        request,
        "dashboard/settings.html",
        {
            "form": form
        }
    )

# ==================================================
# DELETE ORDER
# ==================================================

@login_required(login_url="login")
@seller_required
def order_delete(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id
    )

    if request.method == "POST":

        order.delete()

        messages.success(
            request,
            "تم حذف الطلبية بنجاح."
        )

        return redirect(
            "dashboard_orders"
        )

    return render(
        request,
        "dashboard/order_delete.html",
        {
            "order": order
        }
    )