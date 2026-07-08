from django.contrib import admin
from django.utils.html import format_html

from .models import Client


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("logo_thumb", "name", "website_url", "display_order", "is_active")
    list_editable = ("display_order", "is_active")
    search_fields = ("name",)
    list_filter = ("is_active",)
    readonly_fields = ("logo_preview",)
    fieldsets = (
        (None, {
            "fields": ("name", "logo", "logo_preview", "website_url"),
        }),
        ("Display", {
            "fields": ("display_order", "is_active"),
        }),
    )

    def logo_thumb(self, obj):
        return format_html('<img src="{}" style="height:32px;max-width:100px;object-fit:contain;" />', obj.logo.url)
    logo_thumb.short_description = "Logo"

    def logo_preview(self, obj):
        if obj.logo:
            return format_html('<img src="{}" style="max-height:100px;" />', obj.logo.url)
        return "-"
    logo_preview.short_description = "Logo Preview"
