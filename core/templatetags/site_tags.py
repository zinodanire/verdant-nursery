from django import template
from django.utils.translation import get_language

register = template.Library()


@register.simple_tag
def translate_text(ar, fr):

    lang = get_language() or "ar"

    if lang.startswith("fr"):
        return fr

    return ar