from django.urls import path

from . import views


app_name = "orders"


urlpatterns = [

    path(
        "checkout/",
        views.checkout,
        name="checkout"
    ),


    path(
        "success/<int:order_id>/",
        views.order_success,
        name="order_success"
    ),


    path(
        "my-orders/",
        views.my_orders,
        name="my_orders"
    ),


    path(
        "get-communes/",
        views.get_communes,
        name="get_communes"
    ),


    path(
        "custom-request/",
        views.custom_request,
        name="custom_request"
    ),


    path(
        "custom-success/",
        views.custom_request_success,
        name="custom_request_success"
    ),

]