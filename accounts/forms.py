from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import CustomerProfile





# ==================================================
# REGISTER FORM
# ==================================================

class RegisterForm(UserCreationForm):


    full_name = forms.CharField(
        max_length=200,
        label="الاسم الكامل",
        widget=forms.TextInput(
            attrs={
                "placeholder": "أدخل اسمك الكامل",
            }
        ),
    )



    email = forms.EmailField(
        label="البريد الإلكتروني",
        widget=forms.EmailInput(
            attrs={
                "placeholder": "example@email.com",
            }
        ),
    )



    phone = forms.CharField(
        max_length=20,
        label="رقم الهاتف",
        widget=forms.TextInput(
            attrs={
                "placeholder": "0550123456",
            }
        ),
    )



    class Meta:

        model = User

        fields = (
            "full_name",
            "email",
            "phone",
            "password1",
            "password2",
        )




    def __init__(self,*args,**kwargs):

        super().__init__(*args,**kwargs)


        for field in self.fields.values():

            field.widget.attrs.update({

                "class":
                "w-full border border-gray-300 rounded-xl px-4 py-3 focus:outline-none focus:ring-2 focus:ring-green-600 transition"

            })





    def clean_email(self):

        email = self.cleaned_data["email"]


        if User.objects.filter(
            email=email
        ).exists():

            raise forms.ValidationError(
                "البريد الإلكتروني مستخدم بالفعل."
            )


        return email





    def clean_phone(self):

        phone = self.cleaned_data["phone"]


        if CustomerProfile.objects.filter(
            phone=phone
        ).exists():

            raise forms.ValidationError(
                "رقم الهاتف مستخدم بالفعل."
            )


        return phone





    def save(self,commit=True):

        user = super().save(
            commit=False
        )


        full_name = self.cleaned_data[
            "full_name"
        ].strip()



        parts = full_name.split(
            maxsplit=1
        )



        user.first_name = parts[0]


        user.last_name = (
            parts[1]
            if len(parts)>1
            else ""
        )


        user.username = self.cleaned_data[
            "email"
        ]


        user.email = self.cleaned_data[
            "email"
        ]



        if commit:


            user.save()



            CustomerProfile.objects.create(

                user=user,

                phone=self.cleaned_data[
                    "phone"
                ]

            )



        return user







# ==================================================
# EDIT PROFILE
# ==================================================


class ProfileUpdateForm(forms.ModelForm):


    class Meta:


        model = User


        fields = [

            "first_name",

            "last_name",

            "email",

        ]



        labels = {

            "first_name":
            "الاسم الأول",


            "last_name":
            "اللقب",


            "email":
            "البريد الإلكتروني",

        }



        widgets = {


            "first_name":

            forms.TextInput(
                attrs={
                    "placeholder":
                    "الاسم الأول"
                }
            ),



            "last_name":

            forms.TextInput(
                attrs={
                    "placeholder":
                    "اللقب"
                }
            ),



            "email":

            forms.EmailInput(
                attrs={
                    "placeholder":
                    "example@email.com"
                }
            ),


        }





    def __init__(self,*args,**kwargs):

        super().__init__(*args,**kwargs)


        for field in self.fields.values():

            field.widget.attrs.update({

                "class":
                "w-full border border-gray-300 rounded-xl px-4 py-3 focus:ring-2 focus:ring-green-600 outline-none"

            })







# ==================================================
# EDIT PHONE
# ==================================================


class ProfilePhoneForm(forms.ModelForm):


    class Meta:


        model = CustomerProfile


        fields = [

            "phone",

        ]



        labels = {

            "phone":
            "رقم الهاتف"

        }



        widgets = {


            "phone":

            forms.TextInput(

                attrs={

                    "placeholder":
                    "0550123456"

                }

            )

        }




    def __init__(self,*args,**kwargs):

        super().__init__(*args,**kwargs)


        for field in self.fields.values():

            field.widget.attrs.update({

                "class":
                "w-full border border-gray-300 rounded-xl px-4 py-3 focus:ring-2 focus:ring-green-600 outline-none"

            })