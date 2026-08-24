from django.shortcuts import render, redirect
from django.contrib import messages
from .models import (
    SiteSettings,
    SocialLink,
    ResearchInterest,
    Education,
    Course,
    Experience,
    Publication,
    Project,
    Skill,
    Certificate,
)
from .forms import ContactForm


def home(request):
    site = SiteSettings.objects.first()

    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "sent")
            return redirect(f"{request.path}#contact")
    else:
        form = ContactForm()

    context = {
        "site": site,
        "social_links": SocialLink.objects.all(),
        "research_interests": ResearchInterest.objects.all(),
        "education_list": Education.objects.all(),
        "courses": Course.objects.all(),
        "experience_list": Experience.objects.all(),
        "journal_publications": Publication.objects.filter(publication_type="journal"),
        "conference_publications": Publication.objects.filter(
            publication_type="conference"
        ),
        "projects": Project.objects.all(),
        "technique_skills": Skill.objects.filter(category="technique"),
        "language_skills": Skill.objects.filter(category="language"),
        "certificates": Certificate.objects.all(),
        "contact_form": form,
    }
    return render(request, "portfolio/home.html", context)
