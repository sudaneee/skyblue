from django.contrib import admin

from .models import Resource


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "display_order", "is_active")
    list_editable = ("display_order", "is_active")
    search_fields = ("title", "description", "category")
    list_filter = ("category", "is_active")
