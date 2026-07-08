from django.contrib import admin
from django.utils.html import format_html
from solo.admin import SingletonModelAdmin

from .models import CompanyStatistic, HomePageContent, WhyChooseUsFeature


@admin.register(HomePageContent)
class HomePageContentAdmin(SingletonModelAdmin):
    fieldsets = (
        ("Hero Section", {
            "fields": (
                "hero_headline", "hero_subtitle", "hero_background_image",
                "primary_cta_text", "primary_cta_url",
                "secondary_cta_text", "secondary_cta_url",
            ),
        }),
        ("About Section", {
            "fields": ("about_heading", "about_body", "about_image"),
        }),
        ("Why Choose Us Section", {
            "fields": ("why_heading", "why_subtitle"),
            "description": "The feature cards themselves are managed under "
                           "Why Choose Us Features, below in the admin menu.",
        }),
        ("Statistics Section", {
            "fields": ("stats_heading",),
            "description": "The numbers themselves are managed under "
                           "Company Statistics, below in the admin menu.",
        }),
        ("Homepage Section Visibility", {
            "fields": (
                "show_leadership", "show_services", "show_products",
                "show_portfolio", "show_industries", "show_testimonials",
                "show_clients", "show_blog",
            ),
            "description": "Hide a section instantly without deleting its content underneath.",
        }),
    )


@admin.register(WhyChooseUsFeature)
class WhyChooseUsFeatureAdmin(admin.ModelAdmin):
    list_display = ("title", "icon", "display_order", "is_active")
    list_editable = ("display_order", "is_active")
    search_fields = ("title", "description")
    list_filter = ("is_active",)


@admin.register(CompanyStatistic)
class CompanyStatisticAdmin(admin.ModelAdmin):
    list_display = ("label", "formatted_value", "display_order", "is_active")
    list_editable = ("display_order", "is_active")
    search_fields = ("label",)
    list_filter = ("is_active",)

    def formatted_value(self, obj):
        return format_html("{}{}", obj.value, obj.suffix)
    formatted_value.short_description = "Value"
