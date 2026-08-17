from django.shortcuts import render
from .models import SiteSettings, SocialLink


def home(request):
    context = {
        "site": SiteSettings.objects.first(),
        "social_links": SocialLink.objects.all(),
    }
    return render(request, "portfolio/home.html", context)
