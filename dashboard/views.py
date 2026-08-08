from django.shortcuts import (
    render,
    redirect,
    get_object_or_404,
)

from django.contrib.auth import (
    authenticate,
    login,
    logout,
)

from django.contrib import messages

from django.db.models import (
    Sum,
    Count,
)

from django.db.models.functions import TruncMonth

from django.utils import timezone

from functools import wraps

from django.contrib.auth.models import User


from products.models import (
    Product,
    Category,
)


from orders.models import (
    Order,
    CustomRequest,
    OrderItem,
)


from core.models import ContactMessage


from .models import (
    ActivityLog,
    SiteSettings,
    Expense,
    SocialLink,
)


from .forms import (
    ProductForm,
    CategoryForm,
    SiteSettingsForm,
    ProductImageFormSet,
    ProductVideoForm,
    ProductBulkPriceFormSet,
    SocialLinkFormSet,
)


# ==================================================
# DASHBOARD PERMISSION
# ==================================================

def admin_required(view_func):

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if not request.user.is_authenticated:

            return redirect(
                "dashboard:dashboard_login"
            )

        if not request.user.is_staff:

            logout(request)

            messages.error(
                request,
                "ليس لديك صلاحية الدخول."
            )

            return redirect(
                "dashboard:dashboard_login"
            )

        return view_func(
            request,
            *args,
            **kwargs
        )

    return wrapper


# ==================================================
# LOGIN
# ==================================================

def dashboard_login(request):

    if (
        request.user.is_authenticated
        and request.user.is_staff
    ):

        return redirect(
            "dashboard:dashboard"
        )

    if request.method == "POST":

        username = request.POST.get(
            "username"
        )

        password = request.POST.get(
            "password"
        )

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user and user.is_staff:

            login(
                request,
                user
            )

            ActivityLog.objects.create(
                user=user,
                action="login",
                description="تسجيل دخول إلى لوحة التحكم",
                ip_address=request.META.get(
                    "REMOTE_ADDR"
                )
            )

            return redirect(
                "dashboard:dashboard"
            )

        messages.error(
            request,
            "بيانات الدخول غير صحيحة."
        )

    return render(
        request,
        "dashboard/login.html"
    )


# ==================================================
# LOGOUT
# ==================================================

@admin_required
def dashboard_logout(request):

    ActivityLog.objects.create(
        user=request.user,
        action="logout",
        description="تسجيل خروج من لوحة التحكم",
        ip_address=request.META.get(
            "REMOTE_ADDR"
        )
    )

    logout(request)

    return redirect(
        "dashboard:dashboard_login"
    )


# ==================================================
# DASHBOARD HOME
# ==================================================

@admin_required
def dashboard_home(request):

    # ==========================
    # COUNTERS
    # ==========================

    products_count = Product.objects.count()

    orders_count = Order.objects.count()

    custom_requests_count = CustomRequest.objects.count()

    # ==========================
    # SALES
    # ==========================

    total_sales = Order.objects.aggregate(
        total=Sum("total_price")
    )["total"] or 0

    # ==========================
    # EXPENSES
    # ==========================

    total_expenses = Expense.objects.aggregate(
        total=Sum("amount")
    )["total"] or 0

    # ==========================
    # PROFIT
    # ==========================

    net_profit = (
        total_sales -
        total_expenses
    )

    # ==========================
    # LATEST ORDERS
    # ==========================

    latest_orders = Order.objects.order_by(
        "-created_at"
    )[:5]

    # ==========================
    # LATEST REQUESTS
    # ==========================

    latest_custom_requests = CustomRequest.objects.order_by(
        "-id"
    )[:5]

    return render(
        request,
        "dashboard/index.html",
        {
            "products_count":
                products_count,

            "orders_count":
                orders_count,

            "custom_requests_count":
                custom_requests_count,

            "total_sales":
                total_sales,

            "total_expenses":
                total_expenses,

            "net_profit":
                net_profit,

            "latest_orders":
                latest_orders,

            "latest_custom_requests":
                latest_custom_requests,
        }
    )


# ==================================================
# ORDERS
# ==================================================

@admin_required
def orders_list(request):

    orders = Order.objects.all().order_by(
        "-created_at"
    )

    search = request.GET.get(
        "search"
    )

    if search:

        orders = orders.filter(
            customer_name__icontains=search
        )

    stats = {

        "pending":
            Order.objects.filter(
                status="pending"
            ).count(),

        "confirmed":
            Order.objects.filter(
                status="confirmed"
            ).count(),

        "shipping":
            Order.objects.filter(
                status="shipping"
            ).count(),

        "completed":
            Order.objects.filter(
                status="completed"
            ).count(),

        "cancelled":
            Order.objects.filter(
                status="cancelled"
            ).count(),

        "total":
            Order.objects.count(),
    }

    return render(
        request,
        "dashboard/orders.html",
        {
            "orders": orders,
            "stats": stats,
        }
    )


@admin_required
def order_detail(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id
    )

    if request.method == "POST":

        order.status = request.POST.get(
            "status"
        )

        order.save()

        messages.success(
            request,
            "تم تحديث حالة الطلب بنجاح."
        )

        return redirect(
            "dashboard:dashboard_order_detail",
            order_id=order.id
        )

    return render(
        request,
        "dashboard/order_detail.html",
        {
            "order": order
        }
    )


@admin_required
def order_delete(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id
    )

    if request.method == "POST":

        order_id_value = order.id

        order.delete()

        ActivityLog.objects.create(
            user=request.user,
            action="delete",
            description=f"تم حذف الطلب #{order_id_value}",
            ip_address=request.META.get(
                "REMOTE_ADDR"
            )
        )

        messages.success(
            request,
            "تم حذف الطلب."
        )

        return redirect(
            "dashboard:dashboard_orders"
        )

    return render(
        request,
        "dashboard/order_delete.html",
        {
            "order": order
        }
    )


@admin_required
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

@admin_required
def products_list(request):

    products = Product.objects.all().order_by(
        "-id"
    )

    search = request.GET.get(
        "search"
    )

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

@admin_required
def product_create(request):

    if request.method == "POST":

        form = ProductForm(
            request.POST,
            request.FILES
        )

        image_formset = ProductImageFormSet(
            request.POST,
            request.FILES
        )

        bulk_formset = ProductBulkPriceFormSet(
            request.POST
        )

        video_form = ProductVideoForm(
            request.POST,
            request.FILES
        )

        if (
            form.is_valid()
            and image_formset.is_valid()
            and bulk_formset.is_valid()
            and video_form.is_valid()
        ):

            product = form.save()

            image_formset.instance = product
            image_formset.save()

            bulk_formset.instance = product
            bulk_formset.save()

            video = video_form.save(
                commit=False
            )

            video.product = product

            if video.video:

                video.save()

            ActivityLog.objects.create(
                user=request.user,
                action="create",
                description=f"تم إضافة المنتج: {product.name_ar}",
                ip_address=request.META.get(
                    "REMOTE_ADDR"
                )
            )

            messages.success(
                request,
                "تمت إضافة المنتج."
            )

            return redirect(
                "dashboard:dashboard_products"
            )

    else:

        form = ProductForm()

        image_formset = ProductImageFormSet()

        bulk_formset = ProductBulkPriceFormSet()

        video_form = ProductVideoForm()

    return render(
        request,
        "dashboard/product_create.html",
        {
            "form": form,
            "image_formset": image_formset,
            "bulk_formset": bulk_formset,
            "video_form": video_form,
        }
    )


# ==================================================
# UPDATE PRODUCT
# ==================================================

@admin_required
def product_update(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id
    )

    video_instance = getattr(
        product,
        "video",
        None
    )

    if request.method == "POST":

        form = ProductForm(
            request.POST,
            request.FILES,
            instance=product
        )

        image_formset = ProductImageFormSet(
            request.POST,
            request.FILES,
            instance=product
        )

        bulk_formset = ProductBulkPriceFormSet(
            request.POST,
            instance=product
        )

        video_form = ProductVideoForm(
            request.POST,
            request.FILES,
            instance=video_instance
        )

        if (
            form.is_valid()
            and image_formset.is_valid()
            and bulk_formset.is_valid()
            and video_form.is_valid()
        ):

            product = form.save()

            image_formset.save()

            bulk_formset.save()

            video = video_form.save(
                commit=False
            )

            video.product = product

            if video.video:

                video.save()

            ActivityLog.objects.create(
                user=request.user,
                action="update",
                description=f"تم تعديل المنتج: {product.name_ar}",
                ip_address=request.META.get(
                    "REMOTE_ADDR"
                )
            )

            messages.success(
                request,
                "تم تحديث المنتج."
            )

            return redirect(
                "dashboard:dashboard_products"
            )

    else:

        form = ProductForm(
            instance=product
        )

        image_formset = ProductImageFormSet(
            instance=product
        )

        bulk_formset = ProductBulkPriceFormSet(
            instance=product
        )

        video_form = ProductVideoForm(
            instance=video_instance
        )

    return render(
        request,
        "dashboard/product_create.html",
        {
            "form": form,
            "image_formset": image_formset,
            "bulk_formset": bulk_formset,
            "video_form": video_form,
            "edit": True,
        }
    )


# ==================================================
# DELETE PRODUCT
# ==================================================

@admin_required
def product_delete(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id
    )

    if request.method == "POST":

        product_name = product.name_ar

        product.delete()

        ActivityLog.objects.create(
            user=request.user,
            action="delete",
            description=f"تم حذف المنتج: {product_name}",
            ip_address=request.META.get(
                "REMOTE_ADDR"
            )
        )

        messages.success(
            request,
            "تم حذف المنتج."
        )

        return redirect(
            "dashboard:dashboard_products"
        )

    return render(
        request,
        "dashboard/product_delete.html",
        {
            "product": product
        }
    )


# ==================================================
# CATEGORIES LIST
# ==================================================

@admin_required
def categories_list(request):

    categories = Category.objects.all()

    return render(
        request,
        "dashboard/categories.html",
        {
            "categories": categories
        }
    )


# ==================================================
# CREATE CATEGORY
# ==================================================

@admin_required
def category_create(request):

    if request.method == "POST":

        form = CategoryForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            category = form.save()

            ActivityLog.objects.create(
                user=request.user,
                action="create",
                description=f"تم إضافة التصنيف: {category.name_ar}",
                ip_address=request.META.get(
                    "REMOTE_ADDR"
                )
            )

            messages.success(
                request,
                "تمت إضافة التصنيف."
            )

            return redirect(
                "dashboard:dashboard_categories"
            )

    else:

        form = CategoryForm()

    return render(
        request,
        "dashboard/category_create.html",
        {
            "form": form
        }
    )


# ==================================================
# DELETE CATEGORY
# ==================================================

@admin_required
def category_delete(request, category_id):

    category = get_object_or_404(
        Category,
        id=category_id
    )

    if request.method == "POST":

        category_name = category.name_ar

        category.delete()

        ActivityLog.objects.create(
            user=request.user,
            action="delete",
            description=f"تم حذف التصنيف: {category_name}",
            ip_address=request.META.get(
                "REMOTE_ADDR"
            )
        )

        messages.success(
            request,
            "تم حذف التصنيف."
        )

        return redirect(
            "dashboard:dashboard_categories"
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

@admin_required
def statistics_view(request):

    now = timezone.now()

    today = now.date()

    month_start = today.replace(
        day=1
    )

    year_start = today.replace(
        month=1,
        day=1
    )

    orders = Order.objects.all()

    completed_orders = orders.filter(
        status="completed"
    )

    # ==============================
    # ORDERS
    # ==============================

    total_orders = orders.count()

    today_orders = orders.filter(
        created_at__date=today
    ).count()

    month_orders = orders.filter(
        created_at__date__gte=month_start
    ).count()

    year_orders = orders.filter(
        created_at__date__gte=year_start
    ).count()

    # ==============================
    # SALES
    # ==============================

    total_sales = completed_orders.aggregate(
        total=Sum("total_price")
    )["total"] or 0

    today_sales = completed_orders.filter(
        created_at__date=today
    ).aggregate(
        total=Sum("total_price")
    )["total"] or 0

    month_sales = completed_orders.filter(
        created_at__date__gte=month_start
    ).aggregate(
        total=Sum("total_price")
    )["total"] or 0

    year_sales = completed_orders.filter(
        created_at__date__gte=year_start
    ).aggregate(
        total=Sum("total_price")
    )["total"] or 0

    # ==============================
    # EXPENSES
    # ==============================

    total_expenses = Expense.objects.aggregate(
        total=Sum("amount")
    )["total"] or 0

    month_expenses = Expense.objects.filter(
        created_at__date__gte=month_start
    ).aggregate(
        total=Sum("amount")
    )["total"] or 0

    net_profit = (
        total_sales -
        total_expenses
    )

    # ==============================
    # TOP CUSTOMERS
    # ==============================

    top_customers = completed_orders.values(
        "customer_name",
        "phone"
    ).annotate(
        orders_count=Count("id"),
        total_spent=Sum("total_price")
    ).order_by(
        "-total_spent"
    )[:10]

    # ==============================
    # TOP PRODUCTS
    # ==============================

    top_products = OrderItem.objects.filter(
        order__status="completed"
    ).values(
        "product_name"
    ).annotate(
        quantity=Sum("quantity")
    ).order_by(
        "-quantity"
    )[:10]

    # ==============================
    # MONTHLY CHART
    # ==============================

    monthly_sales = completed_orders.annotate(
        month=TruncMonth("created_at")
    ).values(
        "month"
    ).annotate(
        total=Sum("total_price")
    ).order_by(
        "month"
    )

    chart_labels = [
        item["month"].strftime("%m/%Y")
        for item in monthly_sales
    ]

    chart_values = [
        float(item["total"] or 0)
        for item in monthly_sales
    ]

    return render(
        request,
        "dashboard/statistics.html",
        {
            "total_orders":
                total_orders,

            "today_orders":
                today_orders,

            "month_orders":
                month_orders,

            "year_orders":
                year_orders,

            "total_sales":
                total_sales,

            "today_sales":
                today_sales,

            "month_sales":
                month_sales,

            "year_sales":
                year_sales,

            "total_expenses":
                total_expenses,

            "month_expenses":
                month_expenses,

            "net_profit":
                net_profit,

            "top_customers":
                top_customers,

            "top_products":
                top_products,

            "monthly_sales":
                list(monthly_sales),

            "chart_labels":
                chart_labels,

            "chart_values":
                chart_values,
        }
    )


# ==================================================
# SETTINGS
# ==================================================

@admin_required
def settings_view(request):

    settings_obj, created = SiteSettings.objects.get_or_create(
        id=1
    )

    if request.method == "POST":

        form = SiteSettingsForm(
            request.POST,
            request.FILES,
            instance=settings_obj
        )

        social_formset = SocialLinkFormSet(
            request.POST,
            request.FILES,
            queryset=SocialLink.objects.all()
        )

        if (
            form.is_valid()
            and social_formset.is_valid()
        ):

            form.save()

            social_formset.save()

            ActivityLog.objects.create(
                user=request.user,
                action="update",
                description="تم تحديث إعدادات الموقع ومواقع التواصل",
                ip_address=request.META.get(
                    "REMOTE_ADDR"
                )
            )

            messages.success(
                request,
                "تم حفظ الإعدادات."
            )

            return redirect(
                "dashboard:dashboard_settings"
            )

    else:

        form = SiteSettingsForm(
            instance=settings_obj
        )

        social_formset = SocialLinkFormSet(
            queryset=SocialLink.objects.all()
        )

    return render(
        request,
        "dashboard/settings.html",
        {
            "form": form,
            "social_formset": social_formset,
        }
    )


# ==================================================
# CUSTOM REQUESTS
# ==================================================

@admin_required
def custom_requests_list(request):

    requests_list = CustomRequest.objects.all().order_by(
        "-id"
    )

    return render(
        request,
        "dashboard/custom_requests.html",
        {
            "requests_list": requests_list
        }
    )


# ==================================================
# CUSTOM REQUEST UPDATE
# ==================================================

@admin_required
def custom_request_update(request, request_id):

    custom_request = get_object_or_404(
        CustomRequest,
        id=request_id
    )

    if request.method == "POST":

        custom_request.status = request.POST.get(
            "status"
        )

        custom_request.save()

        messages.success(
            request,
            "تم تحديث حالة الطلب."
        )

    return redirect(
        "dashboard:dashboard_custom_requests"
    )


# ==================================================
# CUSTOM REQUEST DETAIL
# ==================================================

@admin_required
def custom_request_detail(request, request_id):

    custom_request = get_object_or_404(
        CustomRequest,
        id=request_id
    )

    return render(
        request,
        "dashboard/custom_request_detail.html",
        {
            "custom_request": custom_request
        }
    )


# ==================================================
# DELETE CUSTOM REQUEST
# ==================================================

@admin_required
def custom_request_delete(request, request_id):

    custom_request = get_object_or_404(
        CustomRequest,
        id=request_id
    )

    if request.method == "POST":

        custom_request.delete()

        messages.success(
            request,
            "تم حذف الطلب."
        )

        return redirect(
            "dashboard:dashboard_custom_requests"
        )

    return render(
        request,
        "dashboard/custom_request_delete.html",
        {
            "custom_request": custom_request
        }
    )


# ==================================================
# MESSAGES
# ==================================================

@admin_required
def messages_list(request):

    messages_list = ContactMessage.objects.all().order_by(
        "-created_at"
    )

    return render(
        request,
        "dashboard/messages.html",
        {
            "messages_list": messages_list
        }
    )


# ==================================================
# MESSAGE DETAIL
# ==================================================

@admin_required
def message_detail(request, message_id):

    message = get_object_or_404(
        ContactMessage,
        id=message_id
    )

    # عند فتح الرسالة تصبح مقروءة
    if not message.is_read:

        message.is_read = True

        message.save(
            update_fields=["is_read"]
        )

    return render(
        request,
        "dashboard/message_detail.html",
        {
            "message": message
        }
    )


# ==================================================
# DELETE MESSAGE
# ==================================================

@admin_required
def message_delete(request, message_id):

    message = get_object_or_404(
        ContactMessage,
        id=message_id
    )

    if request.method == "POST":

        message.delete()

        messages.success(
            request,
            "تم حذف الرسالة."
        )

        return redirect(
            "dashboard:dashboard_messages"
        )

    return render(
        request,
        "dashboard/message_delete.html",
        {
            "message": message
        }
    )


# ==================================================
# ACTIVITY LOGS
# ==================================================

@admin_required
def activity_logs(request):

    logs = ActivityLog.objects.select_related(
        "user"
    ).order_by(
        "-created_at"
    )

    return render(
        request,
        "dashboard/activity.html",
        {
            "logs": logs
        }
    )


# ==================================================
# EXPENSES LIST
# ==================================================

@admin_required
def expenses_list(request):

    expenses = Expense.objects.all().order_by(
        "-created_at"
    )

    # ==========================
    # SEARCH
    # ==========================

    search = request.GET.get(
        "search"
    )

    if search:

        expenses = expenses.filter(
            title__icontains=search
        )

    # ==========================
    # CATEGORY FILTER
    # ==========================

    category = request.GET.get(
        "category"
    )

    if category:

        expenses = expenses.filter(
            category=category
        )

    # ==========================
    # TOTALS
    # ==========================

    total_expenses = expenses.aggregate(
        total=Sum("amount")
    )["total"] or 0

    total_count = expenses.count()

    today = timezone.now().date()

    today_expenses = expenses.filter(
        created_at__date=today
    ).aggregate(
        total=Sum("amount")
    )["total"] or 0

    month_expenses = expenses.filter(
        created_at__year=today.year,
        created_at__month=today.month
    ).aggregate(
        total=Sum("amount")
    )["total"] or 0

    return render(
        request,
        "dashboard/expenses.html",
        {
            "expenses":
                expenses,

            "total_expenses":
                total_expenses,

            "today_expenses":
                today_expenses,

            "month_expenses":
                month_expenses,

            "total_count":
                total_count,

            "categories":
                Expense.CATEGORY_CHOICES,

            "selected_category":
                category,

            "search":
                search,
        }
    )


# ==================================================
# CREATE EXPENSE
# ==================================================

@admin_required
def expense_create(request):

    if request.method == "POST":

        title = request.POST.get(
            "title"
        )

        amount = request.POST.get(
            "amount"
        )

        category = request.POST.get(
            "category"
        )

        description = request.POST.get(
            "description"
        )

        Expense.objects.create(
            title=title,
            amount=amount,
            category=category,
            description=description,
        )

        ActivityLog.objects.create(
            user=request.user,
            action="create",
            description=f"تم إضافة مصروف: {title}",
            ip_address=request.META.get(
                "REMOTE_ADDR"
            )
        )

        messages.success(
            request,
            "تم إضافة المصروف بنجاح."
        )

        return redirect(
            "dashboard:dashboard_expenses"
        )

    return render(
        request,
        "dashboard/expense_create.html",
        {
            "categories":
                Expense.CATEGORY_CHOICES
        }
    )


# ==================================================
# EXPENSE DETAIL
# ==================================================

@admin_required
def expense_detail(request, expense_id):

    expense = get_object_or_404(
        Expense,
        id=expense_id
    )

    return render(
        request,
        "dashboard/expense_detail.html",
        {
            "expense": expense
        }
    )


# ==================================================
# UPDATE EXPENSE
# ==================================================

@admin_required
def expense_update(request, expense_id):

    expense = get_object_or_404(
        Expense,
        id=expense_id
    )

    if request.method == "POST":

        expense.title = request.POST.get(
            "title"
        )

        expense.amount = request.POST.get(
            "amount"
        )

        expense.category = request.POST.get(
            "category"
        )

        expense.description = request.POST.get(
            "description"
        )

        expense.save()

        ActivityLog.objects.create(
            user=request.user,
            action="update",
            description=f"تم تعديل المصروف: {expense.title}",
            ip_address=request.META.get(
                "REMOTE_ADDR"
            )
        )

        messages.success(
            request,
            "تم تعديل المصروف بنجاح."
        )

        return redirect(
            "dashboard:dashboard_expenses"
        )

    return render(
        request,
        "dashboard/expense_edit.html",
        {
            "expense": expense,
            "categories":
                Expense.CATEGORY_CHOICES
        }
    )


# ==================================================
# DELETE EXPENSE
# ==================================================

@admin_required
def expense_delete(request, expense_id):

    expense = get_object_or_404(
        Expense,
        id=expense_id
    )

    if request.method == "POST":

        title = expense.title

        expense.delete()

        ActivityLog.objects.create(
            user=request.user,
            action="delete",
            description=f"تم حذف المصروف: {title}",
            ip_address=request.META.get(
                "REMOTE_ADDR"
            )
        )

        messages.success(
            request,
            "تم حذف المصروف بنجاح."
        )

        return redirect(
            "dashboard:dashboard_expenses"
        )

    return render(
        request,
        "dashboard/expense_delete.html",
        {
            "expense": expense
        }
    )


# ==================================================
# CUSTOMERS
# ==================================================

@admin_required
def customers_list(request):

    customers = User.objects.filter(
        is_staff=False
    ).order_by(
        "-date_joined"
    )

    search = request.GET.get(
        "search"
    )

    if search:

        customers = customers.filter(
            username__icontains=search
        )

    return render(
        request,
        "dashboard/customers.html",
        {
            "customers": customers
        }
    )


@admin_required
def customer_detail(request, user_id):

    customer = get_object_or_404(
        User,
        id=user_id,
        is_staff=False
    )

    orders = Order.objects.filter(
        user=customer
    ).order_by(
        "-created_at"
    )

    return render(
        request,
        "dashboard/customer_detail.html",
        {
            "customer": customer,
            "orders": orders,
        }
    )

