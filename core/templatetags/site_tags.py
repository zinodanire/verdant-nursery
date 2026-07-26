from django import template
from django.utils.translation import get_language

register = template.Library()


@register.filter
def lang_field(obj, field_name):

    lang = get_language()

    if lang.startswith("fr"):
        value = getattr(obj, f"{field_name}_fr", None)
    else:
        value = getattr(obj, f"{field_name}_ar", None)

    return value or ""


@register.simple_tag
def translate_text(ar, fr):

    lang = get_language() or "ar"

    if lang.startswith("fr"):
        return fr

    return ar