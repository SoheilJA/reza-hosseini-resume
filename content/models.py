from django.db import models


class SiteSettings(models.Model):
    full_name = models.CharField(max_length=200, verbose_name="نام و نام خانوادگی")
    degree_title = models.CharField(max_length=200, verbose_name="عنوان تحصیلی/شغلی")
    tagline = models.TextField(verbose_name="شعار / معرفی کوتاه")
    bio_paragraph = models.TextField(verbose_name="متن بیوگرافی")
    profile_image = models.ImageField(
        upload_to="profile/", blank=True, null=True, verbose_name="عکس پروفایل"
    )
    cv_file = models.FileField(
        upload_to="files/", blank=True, null=True, verbose_name="فایل رزومه"
    )

    email = models.EmailField(verbose_name="ایمیل")
    phone = models.CharField(max_length=30, blank=True, verbose_name="شماره تماس")
    location = models.CharField(max_length=200, blank=True, verbose_name="موقعیت مکانی")

    footer_copyright = models.CharField(
        max_length=300, blank=True, verbose_name="متن کپی‌رایت فوتر"
    )

    class Meta:
        verbose_name = "تنظیمات سایت"
        verbose_name_plural = "تنظیمات سایت"

    def __str__(self):
        return self.full_name


class SocialLink(models.Model):
    platform_name = models.CharField(
        max_length=100,
        verbose_name="نام شبکه اجتماعی",
        help_text="مثلا: LinkedIn, Telegram, WhatsApp",
    )
    icon_name = models.CharField(
        max_length=50,
        verbose_name="نام آیکون",
        help_text="اسم آیکون از Lucide (لیست: lucide.dev/icons) — مثلا: linkedin, send, phone, book-open, graduation-cap",
    )
    url = models.URLField(verbose_name="لینک")
    order = models.PositiveIntegerField(default=0, verbose_name="ترتیب نمایش")

    class Meta:
        verbose_name = "شبکه اجتماعی"
        verbose_name_plural = "شبکه های اجتماعی"
        ordering = ["order"]

    def __str__(self):
        return self.platform_name


class ResearchInterest(models.Model):
    title = models.CharField(max_length=150, verbose_name="عنوان")
    order = models.PositiveIntegerField(default=0, verbose_name="ترتیب نمایش")

    class Meta:
        verbose_name = "حوزه پژوهشی"
        verbose_name_plural = "حوزه های پژوهشی"
        ordering = ["order"]

    def __str__(self):
        return self.title


class Education(models.Model):
    degree_title = models.CharField(max_length=200, verbose_name="عنوان مقطع تحصیلی")
    university = models.CharField(max_length=200, verbose_name="نام دانشگاه")
    period_text = models.CharField(max_length=100, verbose_name="بازه زمانی")
    gpa = models.CharField(max_length=20, blank=True, verbose_name="معدل")
    thesis_title = models.TextField(blank=True, verbose_name="عنوان پایان نامه")
    supervisor = models.CharField(
        max_length=200, blank=True, verbose_name="استاد راهنما"
    )
    order = models.PositiveIntegerField(default=0, verbose_name="ترتیب نمایش")

    class Meta:
        verbose_name = "سابقه تحصیلی"
        verbose_name_plural = "سوابق تحصیلی"
        ordering = ["order"]

    def __str__(self):
        return self.degree_title


class Course(models.Model):
    title = models.CharField(max_length=250, verbose_name="عنوان دوره")
    organization = models.CharField(
        max_length=200, blank=True, verbose_name="برگزارکننده"
    )
    period_text = models.CharField(
        max_length=100, blank=True, verbose_name="بازه زمانی"
    )
    description = models.TextField(blank=True, verbose_name="توضیحات")
    tags = models.CharField(
        max_length=500,
        blank=True,
        verbose_name="مهارت های آموخته شده",
        help_text="با کاما از هم جدا کن",
    )
    order = models.PositiveIntegerField(default=0, verbose_name="ترتیب نمایش")

    class Meta:
        verbose_name = "دوره / کارگاه"
        verbose_name_plural = "دوره ها و کارگاه ها"
        ordering = ["order"]

    def __str__(self):
        return self.title


class Experience(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان شغلی")
    organization = models.CharField(max_length=200, verbose_name="محل کار")
    period_text = models.CharField(max_length=200, verbose_name="بازه زمانی")
    description = models.TextField(blank=True, verbose_name="توضیحات")
    order = models.PositiveIntegerField(default=0, verbose_name="ترتیب نمایش")

    class Meta:
        verbose_name = "تجربه کاری"
        verbose_name_plural = "تجربیات کاری"
        ordering = ["order"]

    def __str__(self):
        return self.title


class Publication(models.Model):
    TYPE_CHOICES = [
        ("journal", "مجله"),
        ("conference", "کنگره / همایش"),
    ]

    STATUS_CHOICES = [
        ("published", "منتشر شده"),
        ("under_review", "مرحله داوری"),
        ("accepted", "پذیرفته شده"),
    ]

    publication_type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        default="journal",
        verbose_name="نوع انتشار",
    )
    title = models.TextField(verbose_name="عنوان مقاله")
    venu = models.CharField(
        max_length=250,
        verbose_name="محل انتشار",
        help_text="نام مجله یا جایی که مقاله رو منتشر کرده",
    )
    date_text = models.CharField(
        max_length=100, blank=True, verbose_name="تاریخ انتشار"
    )
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, verbose_name="وضعیت"
    )
    role = models.CharField(
        max_length=200,
        verbose_name="نقش نویسنده",
        help_text="مثلا: نویسنده اول، نقشت توی این مقاله",
    )
    url = models.URLField(
        blank=True,
        verbose_name="لینک مقاله",
        help_text="لینک صفحه ای که مقاله در اون منتشر شده",
    )
    pdf_url = models.URLField(blank=True, verbose_name="لینک فایل PDF")
    order = models.PositiveIntegerField(default=0, verbose_name="ترتیب نمایش")

    class Meta:
        verbose_name = "مقاله"
        verbose_name_plural = "مقالات و انتشارات"
        ordering = ["order"]

    def __str__(self):
        return self.title


class Project(models.Model):
    title = models.TextField(verbose_name="عنوان پروژه")
    status_label = models.CharField(
        max_length=100,
        verbose_name="وضعیت پروژه",
        help_text="مثلا: در حال انجام / مراحل نهایی",
    )
    description = models.TextField(blank=True, verbose_name="توضیحات")
    order = models.PositiveIntegerField(default=0, verbose_name="ترتیب نمایش")

    class Meta:
        verbose_name = "پروژه"
        verbose_name_plural = "پروژه های در حال انجام"
        ordering = ["order"]

    def __str__(self):
        return self.title[:60]


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ("technique", "مهارت های آزمایشگاهی"),
        ("language", "زبان خارجی"),
    ]
    name = models.CharField(max_length=150, verbose_name="نام مهارت")
    category = models.CharField(
        max_length=20, choices=CATEGORY_CHOICES, verbose_name="دسته بندی"
    )
    level = models.CharField(
        max_length=50,
        blank=True,
        verbose_name="سطح مهارت",
        help_text="مثلا: پیشرفته / متوسط",
    )
    order = models.PositiveIntegerField(default=0, verbose_name="ترتیب نمایش")

    class Meta:
        verbose_name = "مهارت"
        verbose_name_plural = "مهارت ها"
        ordering = ["order"]

    def __str__(self):
        return self.name


class Certificate(models.Model):
    title = models.CharField(max_length=250, verbose_name="عنوان گواهینامه")
    issuer = models.CharField(max_length=200, blank=True, verbose_name="صادرکننده")
    serial_number = models.CharField(
        max_length=100, blank=True, verbose_name="شماره سریال"
    )
    date_text = models.CharField(max_length=100, blank=True, verbose_name="تاریخ صدور")
    verify_url = models.URLField(blank=True, verbose_name="لینک تایید")
    no_expiry = models.BooleanField(default=True, verbose_name="بدون انقضا")
    order = models.PositiveIntegerField(default=0, verbose_name="ترتیب نمایش")

    class Meta:
        verbose_name = "گواهینامه"
        verbose_name_plural = "گواهینامه ها و افتخارات"
        ordering = ["order"]

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=150, verbose_name="نام فرستنده")
    email = models.EmailField(verbose_name="ایمیل فرستنده")
    subject = models.CharField(max_length=250, blank=True, verbose_name="موضوع")
    message = models.TextField(verbose_name="متن پیام")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ارسال")
    is_read = models.BooleanField(default=False, verbose_name="خوانده شده")

    class Meta:
        verbose_name = "پیام تماس"
        verbose_name_plural = "پیام های تماس"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.created_at:%Y-%m-%d}"
