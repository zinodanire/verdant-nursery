from django import forms
from django.core.exceptions import ValidationError

from .models import CustomRequest


class CustomRequestForm(forms.ModelForm):

    website = forms.CharField(
        required=False,
        widget=forms.HiddenInput()
    )

    class Meta:

        model = CustomRequest

        fields = [
            "name",
            "phone",
            "email",
            "tree_name",
            "quantity",
            "image",
            "description",
        ]

        widgets = {

            "name": forms.TextInput(
                attrs={
                    "class": "w-full p-3 rounded-xl border",
                    "placeholder": "الاسم الكامل"
                }
            ),

            "phone": forms.TextInput(
                attrs={
                    "class": "w-full p-3 rounded-xl border",
                    "placeholder": "رقم الهاتف"
                }
            ),

            "email": forms.EmailInput(
                attrs={
                    "class": "w-full p-3 rounded-xl border",
                    "placeholder": "البريد الإلكتروني"
                }
            ),

            "tree_name": forms.TextInput(
                attrs={
                    "class": "w-full p-3 rounded-xl border",
                    "placeholder": "اسم الشجرة المطلوبة"
                }
            ),

            "quantity": forms.NumberInput(
                attrs={
                    "class": "w-full p-3 rounded-xl border",
                    "min": 1
                }
            ),
            "image": forms.ClearableFileInput(
    attrs={
        "class": "w-full p-3 rounded-xl border",
        "accept": "image/*"
    }
),

            "description": forms.Textarea(
                attrs={
                    "class": "w-full p-3 rounded-xl border",
                    "placeholder": "تفاصيل إضافية..."
                }
            ),

        }

    def clean_website(self):

        website = self.cleaned_data.get("website")

        if website:
            raise ValidationError(
                "تم رفض الطلب."
            )

        return website
         