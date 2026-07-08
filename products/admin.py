from django.contrib import admin
from django.utils.html import format_html

from .models import Product, ProductBenefit, ProductFeature, ProductScreenshot


class ProductFeatureInline(admin.TabularInline):
    model = ProductFeature
    extra = 1
    fields = ("icon", "title", "description", "display_order")


class ProductBenefitInline(admin.TabularInline):
    model = ProductBenefit
    extra = 1
    fields = ("icon", "title", "description", "display_order")


class ProductScreenshotInline(admin.TabularInline):
    model = ProductScreenshot
    extra = 1
    fields = ("image", "caption", "display_order")


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("logo_thumb", "name", "status", "display_order", "is_featured", "is_active")
    list_editable = ("display_order", "is_featured", "is_active")
    search_fields = ("name", "short_description")
    list_filter = ("status", "is_active", "is_featured")
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("logo_preview",)
    inlines = [ProductFeatureInline, ProductBenefitInline, ProductScreenshotInline]
    fieldsets = (
        (None, {
            "fields": ("name", "slug", "short_description", "full_description", "status"),
        }),
        ("Logo", {
            "fields": ("logo", "logo_preview"),
        }),
        ("Display", {
            "fields": ("display_order", "is_featured", "is_active"),
        }),
        ("SEO", {
            "classes": ("collapse",),
            "fields": ("meta_title", "meta_description", "og_image", "keywords"),
        }),
    )

    def logo_thumb(self, obj):
        if obj.logo:
            return format_html('<img src="{}" style="height:36px;width:56px;object-fit:contain;" />', obj.logo.url)
        return "-"
    logo_thumb.short_description = "Logo"

    def logo_preview(self, obj):
        if obj.logo:
            return format_html('<img src="{}" style="max-height:120px;" />', obj.logo.url)
        return "-"
    logo_preview.short_description = "Logo Preview"
