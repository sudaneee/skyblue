from django.contrib import admin
from django.utils.html import format_html

from .models import Testimonial


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("photo_thumb", "client_name", "client_company", "rating", "display_order", "is_featured", "is_active")
    list_editable = ("display_order", "is_featured", "is_active")
    search_fields = ("client_name", "client_company", "quote")
    list_filter = ("is_active", "is_featured", "rating")
    readonly_fields = ("photo_preview",)
    fieldsets = (
        (None, {
            "fields": ("client_name", "client_position", "client_company", "photo", "photo_preview", "quote", "rating"),
        }),
        ("Display", {
            "fields": ("display_order", "is_featured", "is_active"),
        }),
    )

    def photo_thumb(self, obj):
        if obj.photo:
            return format_html('<img src="{}" style="height:36px;width:36px;object-fit:cover;border-radius:50%;" />', obj.photo.url)
        return "-"
    photo_thumb.short_description = "Photo"

    def photo_preview(self, obj):
        if obj.photo:
            return format_html('<img src="{}" style="max-height:120px;border-radius:.5rem;" />', obj.photo.url)
        return "-"
    photo_preview.short_description = "Photo Preview"
