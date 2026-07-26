from django import template
from django.utils.translation import get_language

register = template.Library()


@register.filter(name="name")
def name(obj):
    """
    يعرض الاسم حسب اللغة الحالية.
    """
    if obj is None:
        return ""

    lang = get_language() or "ar"

    if lang.startswith("fr"):
        return getattr(obj, "name_fr", "") or getattr(obj, "name_ar", "")

    return getattr(obj, "name_ar", "") or getattr(obj, "name_fr", "")


@register.filter(name="description")
def description(obj):
    """
    يعرض الوصف حسب اللغة الحالية.
    """
    if obj is None:
        return ""

    lang = get_language() or "ar"

    if lang.startswith("fr"):
        return getattr(obj, "description_fr", "") or getattr(obj, "description_ar", "")

    return getattr(obj, "description_ar", "") or getattr(obj, "description_fr", "")


@register.filter(name="site_name")
def site_name(obj):
    """
    يعرض اسم الموقع حسب اللغة الحالية.
    """
    if obj is None:
        return ""

    lang = get_language() or "ar"

    if lang.startswith("fr"):
        return getattr(obj, "site_name_fr", "") or getattr(obj, "site_name_ar", "")

    return getattr(obj, "site_name_ar", "") or getattr(obj, "site_name_fr", "")


@register.filter(name="slogan")
def slogan(obj):
    """
    يعرض شعار الموقع حسب اللغة الحالية.
    """
    if obj is None:
        return ""

    lang = get_language() or "ar"

    if lang.startswith("fr"):
        return getattr(obj, "slogan_fr", "") or getattr(obj, "slogan_ar", "")

    return getattr(obj, "slogan_ar", "") or getattr(obj, "slogan_fr", "")


@register.filter(name="category_name")
def category_name(obj):
    """
    يعرض اسم التصنيف حسب اللغة الحالية.
    """
    return name(obj)