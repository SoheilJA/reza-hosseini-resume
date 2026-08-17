from django.db import models


class SiteSettings(models.Model):
    full_name = models.CharField(max_length=200)
    degree_title = models.CharField(max_length=200)
    tagline = models.TextField()
    bio_paragraph = models.TextField()
    profile_image = models.ImageField(upload_to="profile/", blank=True, null=True)
    cv_file = models.FileField(upload_to="files/", blank=True, null=True)

    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    location = models.CharField(max_length=200, blank=True)

    contact_recipient_email = models.EmailField(
        help_text="ایمیلی که پیام های فرم تماس بهش ارسال میشه"
    )
    send_contact_email = models.BooleanField(default=True)

    footer_copyright = models.CharField(max_length=300, blank=True)

    class Meta:
        verbose_name = "تنظیمات سایت"
        verbose_name_plural = "تنظیمات سایت"

    def __str__(self):
        return self.full_name


class SocialLink(models.Model):
    platform_name = models.CharField(
        max_length=100, help_text="مثلا: LinkedIn, Telegram, WhatsApp"
    )
    icon_name = models.CharField(
        max_length=50,
        help_text="اسم آیکون از Lucide (لیست: lucide.dev/icons) — مثلا: linkedin, send, phone, book-open, graduation-cap",
    )
    url = models.URLField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.platform_name


class ResearchInterest(models.Model):
    title = models.CharField(max_length=150)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class Education(models.Model):
    degree_title = models.CharField(max_length=200)
    university = models.CharField(max_length=200)
    period_text = models.CharField(max_length=100)
    gpa = models.CharField(max_length=20, blank=True)
    thesis_title = models.TextField(blank=True)
    supervisor = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.degree_title


class Course(models.Model):
    title = models.CharField(max_length=250)
    organization = models.CharField(max_length=200, blank=True)
    period_text = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    tags = models.CharField(
        max_length=500, blank=True, help_text="با کاما از هم جدا کن"
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class Experience(models.Model):
    title = models.CharField(max_length=200)
    organization = models.CharField(max_length=200)
    period_text = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class Publication(models.Model):
    STATUS_CHOICES = [
        ("published", "منتشر شده"),
        ("under_review", "مرحله داوری"),
        ("accepted", "پذیرفته‌شده"),
    ]

    title = models.TextField()
    venu = models.CharField(
        max_length=250, help_text="نام مجله یا جایی که مقاله رو منتشر کرده"
    )
    date_text = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    role = models.CharField(
        max_length=200, help_text="مثلا : نوسینده اول  ، نقشت توی این مقاله"
    )
    doi_url = models.URLField(blank=True)
    pdf_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class Project(models.Model):
    title = models.TextField()
    status_label = models.CharField(
        max_length=100, help_text="مثلا: در حال انجام / مراحل نهایی"
    )
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title[:60]


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ("technique", "مهارت های آزمایشگاهی"),
        ("language", "زبان خارجی"),
    ]
    name = models.CharField(max_length=150)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    level = models.CharField(
        max_length=50, blank=True, help_text="مثلا: پیشرفته / متوسط"
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.name


class Certificate(models.Model):
    title = models.CharField(max_length=250)
    issuer = models.CharField(max_length=200, blank=True)
    serial_number = models.CharField(max_length=100, blank=True)
    date_text = models.CharField(max_length=100, blank=True)
    verify_url = models.URLField(blank=True)
    no_expiry = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=250, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.created_at:%Y-%m-%d}"
