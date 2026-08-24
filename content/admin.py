from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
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
    ContactMessage,
)


@admin.register(SiteSettings)
class SiteSettingsAdmin(TranslationAdmin):
    def has_add_permission(self, request):
        # singleton: اگه یه رکورد هست، دیگه نذار رکورد جدید بسازه
        return not SiteSettings.objects.exists()


@admin.register(ResearchInterest)
class ResearchInterestAdmin(TranslationAdmin):
    list_display = ("title", "order")
    list_editable = ("order",)


@admin.register(Education)
class EducationAdmin(TranslationAdmin):
    list_display = ("degree_title", "university", "period_text", "order")
    list_editable = ("order",)


@admin.register(Course)
class CourseAdmin(TranslationAdmin):
    list_display = ("title", "organization", "period_text", "order")
    list_editable = ("order",)


@admin.register(Experience)
class ExperienceAdmin(TranslationAdmin):
    list_display = ("title", "organization", "period_text", "order")
    list_editable = ("order",)


@admin.register(Publication)
class PublicationAdmin(TranslationAdmin):
    list_display = ("title", "publication_type", "venu", "status", "order")
    list_editable = ("order",)
    list_filter = ("status",)


@admin.register(Project)
class ProjectAdmin(TranslationAdmin):
    list_display = ("title", "status_label", "order")
    list_editable = ("order",)


@admin.register(Skill)
class SkillAdmin(TranslationAdmin):
    list_display = ("name", "category", "level", "order")
    list_editable = ("order",)
    list_filter = ("category",)


@admin.register(Certificate)
class CertificateAdmin(TranslationAdmin):
    list_display = ("title", "issuer", "date_text", "order")
    list_editable = ("order",)


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ("platform_name", "icon_name", "url", "order")
    list_editable = ("order",)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at", "is_read")
    list_filter = ("is_read",)
    readonly_fields = ("name", "email", "subject", "message", "created_at")

    def has_add_permission(self, request):
        return False  # پیام‌ها فقط از فرم سایت میان، نه دستی از ادمین
