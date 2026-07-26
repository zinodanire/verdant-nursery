from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns

# ==========================================================
# المسارات التي لا تتأثر ببادئة اللغة (NON-TRANSLATED URLS)
# ==========================================================
urlpatterns = [
    # مسار تحويل اللغة الرسمي لـ Django
    path(
        "i18n/",
        include("django.conf.urls.i18n"),
    ),
]

# ==========================================================
# المسارات المترجمة برمز اللغة (ar/ / fr/)
# ==========================================================
urlpatterns += i18n_patterns(
    # Home
   path(
    "",
    include("core.urls"),
),
    # Admin
    path(
        "admin/",
        admin.site.urls,
    ),

    # Products
    path(
        "products/",
        include("products.urls"),
    ),

    # Cart
    path(
        "cart/",
        include("cart.urls"),
    ),

    # Orders
    path(
        "orders/",
        include("orders.urls"),
    ),

    # Accounts
    path(
        "accounts/",
        include("accounts.urls"),
    ),

    # Dashboard
    path(
        "redouane-panel-94KxT8vL/",
        include("dashboard.urls"),
    ),
    
    # يمكنك إضافة prefix_default_language=False هنا إذا أردت عدم إظهار /ar/ للغة الافتراضية
)

# ==========================================================
# MEDIA & STATIC FILES (DEBUG MODE)
# ==========================================================
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )
    urlpatterns += static(
        settings.STATIC_URL,
        document_root=settings.STATIC_ROOT,
    )