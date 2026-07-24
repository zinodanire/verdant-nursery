from django.contrib import messages

from django.contrib.auth import (
    authenticate,
    login,
    logout,
)

from django.contrib.auth.decorators import login_required

from django.shortcuts import (
    render,
    redirect,
)

from django_ratelimit.decorators import ratelimit

from .forms import (
    RegisterForm,
    ProfileUpdateForm,
    ProfilePhoneForm,
)



# ==========================================
# REGISTER
# ==========================================

@ratelimit(
    key="ip",
    rate="3/m",
    method="POST",
    block=True,
)
def register(request):

    if request.user.is_authenticated:
        return redirect("/")


    if request.method == "POST":

        form = RegisterForm(request.POST)


        if form.is_valid():

            user = form.save()


            # مهم جدا
            # أي حساب جديد = زبون عادي
            user.is_staff = False
            user.is_superuser = False
            user.save()


            login(
                request,
                user
            )


            messages.success(
                request,
                "تم إنشاء حسابك بنجاح."
            )


            return redirect(
                "home"
            )


    else:

        form = RegisterForm()



    return render(
        request,
        "accounts/register.html",
        {
            "form": form
        }
    )





# ==========================================
# LOGIN
# ==========================================

@ratelimit(
    key="ip",
    rate="5/m",
    method="POST",
    block=True,
)
def login_view(request):


    if request.user.is_authenticated:


        if request.user.is_staff:

            return redirect(
                "dashboard"
            )


        return redirect("/")


    if request.method == "POST":


        email = request.POST.get(
            "email"
        )


        password = request.POST.get(
            "password"
        )



        user = authenticate(
            request,
            username=email,
            password=password,
        )



        if user:


            login(
                request,
                user
            )


            messages.success(
                request,
                "تم تسجيل الدخول بنجاح."
            )



            # المدير فقط
            if user.is_staff:

                return redirect(
                    "dashboard"
                )



            # الزبون
            return redirect(
                "home"
            )



        messages.error(
            request,
            "البريد الإلكتروني أو كلمة المرور غير صحيحة."
        )



    return render(
        request,
        "accounts/login.html"
    )





# ==========================================
# LOGOUT
# ==========================================

def logout_view(request):

    logout(request)


    messages.success(
        request,
        "تم تسجيل الخروج."
    )


    return redirect(
        "home"
    )





# ==========================================
# CUSTOMER PROFILE
# ==========================================

@login_required
def profile(request):

    orders = request.user.orders.all().order_by(
        "-created_at"
    )


    return render(
        request,
        "accounts/profile.html",
        {
            "orders": orders
        }
    )





# ==========================================
# EDIT PROFILE
# ==========================================

@login_required
def edit_profile(request):


    profile = request.user.customerprofile



    if request.method == "POST":


        user_form = ProfileUpdateForm(
            request.POST,
            instance=request.user
        )


        phone_form = ProfilePhoneForm(
            request.POST,
            instance=profile
        )



        if user_form.is_valid() and phone_form.is_valid():


            user_form.save()

            phone_form.save()



            messages.success(
                request,
                "تم تحديث معلوماتك بنجاح."
            )



            return redirect(
                "accounts:profile"
            )



    else:


        user_form = ProfileUpdateForm(
            instance=request.user
        )


        phone_form = ProfilePhoneForm(
            instance=profile
        )



    return render(
        request,
        "accounts/edit_profile.html",
        {
            "user_form": user_form,
            "phone_form": phone_form,
        }
    )