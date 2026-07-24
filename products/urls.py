from django.urls import path
from . import views

urlpatterns = [

    path(
        "",
        views.product_list,
        name="products"
    ),

    path(
        "<int:id>/",
        views.product_detail,
        name="product_detail"
    ),

    path(
        "<int:id>/price/",
        views.get_product_price,
        name="get_product_price"
    ),

]