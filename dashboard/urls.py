from django.urls import path
from . import views

app_name = "dashboard"

urlpatterns = [

    # =============================
    # Dashboard Authentication
    # =============================

    path(
        "login/",
        views.dashboard_login,
        name="dashboard_login",
    ),

    path(
        "logout/",
        views.dashboard_logout,
        name="dashboard_logout",
    ),


    # =============================
    # Dashboard Home
    # =============================

    path(
        "",
        views.dashboard_home,
        name="dashboard",
    ),

    path(
        "home/",
        views.dashboard_home,
        name="dashboard_home",
    ),


    # =============================
    # Orders
    # =============================

    path(
        "orders/",
        views.orders_list,
        name="dashboard_orders",
    ),

    path(
        "orders/<int:order_id>/",
        views.order_detail,
        name="dashboard_order_detail",
    ),

    path(
        "orders/delete/<int:order_id>/",
        views.order_delete,
        name="dashboard_order_delete",
    ),

    path(
        "orders/print/<int:order_id>/",
        views.print_order,
        name="print_order",
    ),


    # =============================
    # Products
    # =============================

    path(
        "products/",
        views.products_list,
        name="dashboard_products",
    ),

    path(
        "products/create/",
        views.product_create,
        name="dashboard_product_create",
    ),

    path(
        "products/create-alias/",
        views.product_create,
        name="product_create",
    ),

    path(
        "products/update/<int:product_id>/",
        views.product_update,
        name="dashboard_product_update",
    ),

    path(
        "products/update-alias/<int:product_id>/",
        views.product_update,
        name="product_update",
    ),

    path(
        "products/delete/<int:product_id>/",
        views.product_delete,
        name="dashboard_product_delete",
    ),

    path(
        "products/delete-alias/<int:product_id>/",
        views.product_delete,
        name="product_delete",
    ),


    # =============================
    # Customers
    # =============================

    path(
        "customers/",
        views.customers_list,
        name="dashboard_customers",
    ),

    path(
        "customers/<int:user_id>/",
        views.customer_detail,
        name="dashboard_customer_detail",
    ),


    # =============================
    # Categories
    # =============================

    path(
        "categories/",
        views.categories_list,
        name="dashboard_categories",
    ),

    path(
        "categories/create/",
        views.category_create,
        name="dashboard_category_create",
    ),

    path(
        "categories/create-alias/",
        views.category_create,
        name="category_create",
    ),

    path(
        "categories/delete/<int:category_id>/",
        views.category_delete,
        name="dashboard_category_delete",
    ),

    path(
        "categories/delete-alias/<int:category_id>/",
        views.category_delete,
        name="category_delete",
    ),


    # =============================
    # Statistics
    # =============================

    path(
        "statistics/",
        views.statistics_view,
        name="dashboard_statistics",
    ),


    # =============================
    # Expenses
    # =============================

    path(
        "expenses/",
        views.expenses_list,
        name="dashboard_expenses",
    ),

    path(
        "expenses/create/",
        views.expense_create,
        name="dashboard_expense_create",
    ),

    path(
        "expenses/<int:expense_id>/",
        views.expense_detail,
        name="dashboard_expense_detail",
    ),

    path(
        "expenses/<int:expense_id>/edit/",
        views.expense_update,
        name="dashboard_expense_update",
    ),

    path(
        "expenses/<int:expense_id>/delete/",
        views.expense_delete,
        name="dashboard_expense_delete",
    ),


    # =============================
    # Settings
    # =============================

    path(
        "settings/",
        views.settings_view,
        name="dashboard_settings",
    ),


    # =============================
    # Custom Requests
    # =============================

    path(
        "custom-requests/",
        views.custom_requests_list,
        name="dashboard_custom_requests",
    ),

    path(
        "custom-requests/update/<int:request_id>/",
        views.custom_request_update,
        name="dashboard_custom_request_update",
    ),

    path(
        "custom-requests/delete/<int:request_id>/",
        views.custom_request_delete,
        name="dashboard_custom_request_delete",
    ),

    path(
        "custom-requests/<int:request_id>/",
        views.custom_request_detail,
        name="dashboard_custom_request_detail",
    ),


    # =============================
    # Messages
    # =============================

    path(
        "messages/",
        views.messages_list,
        name="dashboard_messages",
    ),

    path(
        "messages/<int:message_id>/",
        views.message_detail,
        name="dashboard_message_detail",
    ),

    path(
        "messages/delete/<int:message_id>/",
        views.message_delete,
        name="dashboard_message_delete",
    ),


    # =============================
    # Activity Logs
    # =============================

    path(
        "activity/",
        views.activity_logs,
        name="activity_logs",
    ),
]

