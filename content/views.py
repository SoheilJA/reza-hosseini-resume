from django.shortcuts import render
from .models import (
    SiteSettings,
    SocialLink,
    ResearchInterest,
    Education,
    Course,
    Experience,
    Publication,
)


def home(request):
    context = {
        "site": SiteSettings.objects.first(),
        "social_links": SocialLink.objects.all(),
        "research_interests": ResearchInterest.objects.all(),
        "education_list": Education.objects.all(),
        "courses": Course.objects.all(),
        "experience_list": Experience.objects.all(),
        "publications": Publication.objects.all(),
    }
    return render(request, "portfolio/home.html", context)
