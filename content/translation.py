from modeltranslation.translator import register, TranslationOptions
from .models import (
    SiteSettings,
    ResearchInterest,
    Education,
    Course,
    Experience,
    Publication,
    Project,
    Skill,
    Certificate,
    SocialLink,
)


@register(SiteSettings)
class SiteSettingsTranslationOptions(TranslationOptions):
    fields = (
        "full_name",
        "degree_title",
        "tagline",
        "bio_paragraph",
        "location",
        "footer_copyright",
    )


@register(ResearchInterest)
class ResearchInterestTranslationOptions(TranslationOptions):
    fields = ("title",)


@register(Education)
class EducationTranslationOptions(TranslationOptions):
    fields = ("degree_title", "university", "period_text", "thesis_title", "supervisor")


@register(Course)
class CourseTranslationOptions(TranslationOptions):
    fields = ("title", "organization", "period_text", "description", "tags")


@register(Experience)
class ExperienceTranslationOptions(TranslationOptions):
    fields = ("title", "organization", "period_text", "description")


@register(Publication)
class PublicationTranslationOptions(TranslationOptions):
    fields = ("date_text", "role", "venu")  # title عمداً ترجمه نمی‌شه (اسم علمی ثابت)


@register(Project)
class ProjectTranslationOptions(TranslationOptions):
    fields = ("status_label", "description")  # title ترجمه نمی‌شه


@register(Skill)
class SkillTranslationOptions(TranslationOptions):
    fields = ("name", "level")


@register(Certificate)
class CertificateTranslationOptions(TranslationOptions):
    fields = ("title", "issuer", "date_text")


@register(SocialLink)
class SocialLinkTranslationOptions(TranslationOptions):
    fields = ("platform_name",)
