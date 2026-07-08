from django.contrib import admin
from django.utils.html import format_html
from solo.admin import SingletonModelAdmin

from .models import SiteConfiguration


@admin.register(SiteConfiguration)
class SiteConfigurationAdmin(SingletonModelAdmin):
    fieldsets = (
        ("Identity", {
            "fields": ("company_name", "tagline", "short_description", "logo", "logo_preview", "logo_dark", "favicon"),
        }),
        ("Contact", {
            "fields": ("email", "phone", "phone_secondary", "address"),
        }),
        ("Social Media", {
            "fields": ("facebook_url", "twitter_url", "linkedin_url", "instagram_url", "youtube_url"),
        }),
        ("Footer", {
            "fields": ("footer_about_text", "copyright_text"),
        }),
        ("Default SEO", {
            "fields": ("default_meta_title", "default_meta_description", "default_og_image"),
        }),
        ("Analytics", {
            "fields": ("google_analytics_id",),
        }),
    )
    readonly_fields = ("logo_preview",)

    def logo_preview(self, obj):
        if obj.logo:
            return format_html('<img src="{}" style="max-height:80px;" />', obj.logo.url)
        return "-"
    logo_preview.short_description = "Logo Preview"
