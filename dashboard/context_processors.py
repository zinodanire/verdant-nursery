from .models import SiteSettings, SocialLink


def site_settings(request):

    settings = SiteSettings.objects.first()

    social_links = SocialLink.objects.filter(
        active=True
    ).order_by(
        "order"
    )

    return {

        "site_settings": settings,

        "social_links": social_links,

    }