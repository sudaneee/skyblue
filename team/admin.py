from django.contrib import admin
from django.utils.html import format_html

from .models import Leader


@admin.register(Leader)
class LeaderAdmin(admin.ModelAdmin):
    list_display = ("photo_thumb", "name", "position", "display_order", "is_active")
    list_editable = ("display_order", "is_active")
    search_fields = ("name", "position", "specialization")
    list_filter = ("is_active",)
    readonly_fields = ("photo_preview",)
    fieldsets = (
        (None, {
            "fields": ("name", "position", "specialization", "photo", "photo_preview", "bio"),
        }),
        ("Contact & Social", {
            "fields": ("email", "linkedin_url", "twitter_url"),
        }),
        ("Display", {
            "fields": ("display_order", "is_active", "is_featured"),
        }),
    )

    def photo_thumb(self, obj):
        if obj.photo:
            return format_html('<img src="{}" style="height:36px;width:36px;object-fit:cover;border-radius:50%;" />', obj.photo.url)
        return "-"
    photo_thumb.short_description = "Photo"

    def photo_preview(self, obj):
        if obj.photo:
            return format_html('<img src="{}" style="max-height:150px;border-radius:.5rem;" />', obj.photo.url)
        return "-"
    photo_preview.short_description = "Photo Preview"
