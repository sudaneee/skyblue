from django.contrib import admin
from django.utils.html import format_html

from .models import Service, ServiceGalleryImage


class ServiceGalleryImageInline(admin.TabularInline):
    model = ServiceGalleryImage
    extra = 1
    fields = ("image", "caption", "display_order")


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("banner_thumb", "title", "display_order", "is_featured", "is_active")
    list_editable = ("display_order", "is_featured", "is_active")
    search_fields = ("title", "short_description")
    list_filter = ("is_active", "is_featured")
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ("banner_preview",)
    inlines = [ServiceGalleryImageInline]
    fieldsets = (
        (None, {
            "fields": ("icon", "title", "slug", "short_description", "full_description"),
        }),
        ("Banner", {
            "fields": ("banner_image", "banner_preview"),
        }),
        ("Display", {
            "fields": ("display_order", "is_featured", "is_active"),
        }),
        ("SEO", {
            "classes": ("collapse",),
            "fields": ("meta_title", "meta_description", "og_image", "keywords"),
        }),
    )

    def banner_thumb(self, obj):
        if obj.banner_image:
            return format_html('<img src="{}" style="height:36px;width:56px;object-fit:cover;border-radius:.25rem;" />', obj.banner_image.url)
        return "-"
    banner_thumb.short_description = "Banner"

    def banner_preview(self, obj):
        if obj.banner_image:
            return format_html('<img src="{}" style="max-height:150px;border-radius:.5rem;" />', obj.banner_image.url)
        return "-"
    banner_preview.short_description = "Banner Preview"
