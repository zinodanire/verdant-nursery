from django.contrib.auth.signals import (
    user_logged_in,
    user_logged_out
)

from django.dispatch import receiver

from .models import ActivityLog



def get_client_ip(request):

    x_forwarded_for = request.META.get(
        "HTTP_X_FORWARDED_FOR"
    )

    if x_forwarded_for:

        ip = x_forwarded_for.split(",")[0]

    else:

        ip = request.META.get(
            "REMOTE_ADDR"
        )

    return ip



# =====================================
# LOGIN LOG
# =====================================

@receiver(user_logged_in)
def log_user_login(
    sender,
    request,
    user,
    **kwargs
):

    ActivityLog.objects.create(

        user=user,

        action="login",

        description="تم تسجيل الدخول",

        ip_address=get_client_ip(request)

    )



# =====================================
# LOGOUT LOG
# =====================================

@receiver(user_logged_out)
def log_user_logout(

    sender,

    request,

    user,

    **kwargs

):

    ActivityLog.objects.create(

        user=user,

        action="logout",

        description="تم تسجيل الخروج",

        ip_address=get_client_ip(request)

    )