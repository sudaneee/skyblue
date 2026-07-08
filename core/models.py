from django.db import models
from solo.models import SingletonModel


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class OrderableModel(models.Model):
    display_order = models.PositiveIntegerField(
        default=0,
        help_text="Lower numbers appear first.",
    )

    class Meta:
        abstract = True
        ordering = ["display_order"]


class PublishableModel(models.Model):
    is_active = models.BooleanField(
        default=True,
        db_index=True,
        help_text="Untick to hide this from the site without deleting it.",
    )
    is_featured = models.BooleanField(
        default=False,
        help_text="Featured items may be highlighted on the homepage.",
    )

    class Meta:
        abstract = True


class SEOModel(models.Model):
    slug = models.SlugField(max_length=255, unique=True)
    meta_title = models.CharField(max_length=70, blank=True)
    meta_description = models.CharField(max_length=160, blank=True)
    og_image = models.ImageField(upload_to="seo/", blank=True, null=True)
    keywords = models.CharField(max_length=255, blank=True)

    class Meta:
        abstract = True


class SiteConfiguration(SingletonModel):
    """Site-wide settings editable from the admin. There is only ever one row."""

    # Identity
    company_name = models.CharField(max_length=150, default="Skyblue Technology")
    tagline = models.CharField(max_length=255, blank=True)
    short_description = models.TextField(blank=True)
    logo = models.ImageField(upload_to="site/", blank=True, null=True)
    logo_dark = models.ImageField(upload_to="site/", blank=True, null=True)
    favicon = models.ImageField(upload_to="site/", blank=True, null=True)

    # Contact
    email = models.EmailField(default="info@skybluetech.ng")
    phone = models.CharField(max_length=30, blank=True)
    phone_secondary = models.CharField(max_length=30, blank=True)
    address = models.CharField(max_length=255, default="Zaria, Kaduna State, Nigeria")

    # Social
    facebook_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)

    # Footer
    footer_about_text = models.TextField(blank=True)
    copyright_text = models.CharField(max_length=255, blank=True)

    # Default SEO fallback (used when a page has no SEO fields of its own)
    default_meta_title = models.CharField(max_length=70, blank=True)
    default_meta_description = models.CharField(max_length=160, blank=True)
    default_og_image = models.ImageField(upload_to="seo/", blank=True, null=True)

    # Analytics
    google_analytics_id = models.CharField(max_length=50, blank=True)

    class Meta:
        verbose_name = "Site Configuration"

    def __str__(self):
        return "Site Configuration"
