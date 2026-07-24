from .models import SiteSettings


def site_settings(request):
    settings_obj, created = SiteSettings.objects.get_or_create(id=1)

    return {
        "site_settings": settings_obj
    }