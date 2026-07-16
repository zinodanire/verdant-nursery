from django.urls import path
from . import views


urlpatterns = [

    path(
        "checkout/",
        views.checkout,
        name="checkout",
    ),


    path(
        "get-communes/",
        views.get_communes,
        name="get_communes",
    ),


    path(
        "success/<int:order_id>/",
        views.order_success,
        name="order_success",
    ),

]