from django.urls import path
from django.shortcuts import redirect
from . import views


def dashboard_redirect(request):
    return redirect("dashboard_orders")


urlpatterns = [

    # الصفحة الرئيسية
    path(
        "",
        dashboard_redirect,
        name="dashboard"
    ),

    # =====================
    # ORDERS
    # =====================

    path(
        "orders/",
        views.orders_list,
        name="dashboard_orders"
    ),

    path(
        "orders/<int:order_id>/",
        views.order_detail,
        name="dashboard_order_detail"
    ),

    path(
        "orders/<int:order_id>/print/",
        views.print_order,
        name="print_order"
    ),

    path(
        "orders/<int:order_id>/delete/",
        views.order_delete,
        name="dashboard_order_delete"
    ),

    # =====================
    # PRODUCTS
    # =====================

    path(
        "products/",
        views.products_list,
        name="dashboard_products"
    ),

    path(
        "products/create/",
        views.product_create,
        name="product_create"
    ),

    path(
        "products/<int:product_id>/edit/",
        views.product_update,
        name="product_update"
    ),

    path(
        "products/<int:product_id>/delete/",
        views.product_delete,
        name="product_delete"
    ),

    # =====================
    # CATEGORIES
    # =====================

    path(
        "categories/",
        views.categories_list,
        name="dashboard_categories"
    ),

    path(
        "categories/create/",
        views.category_create,
        name="category_create"
    ),

    path(
        "categories/<int:category_id>/delete/",
        views.category_delete,
        name="category_delete"
    ),

    # =====================
    # STATISTICS
    # =====================

    path(
        "statistics/",
        views.statistics_view,
        name="dashboard_statistics"
    ),

    # =====================
    # SETTINGS
    # =====================

    path(
        "settings/",
        views.settings_view,
        name="dashboard_settings"
    ),
]