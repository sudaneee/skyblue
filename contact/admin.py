from django.contrib import admin

from .models import ContactSubmission, OfficeLocation


@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at", "is_read")
    list_editable = ("is_read",)
    search_fields = ("name", "email", "subject", "message")
    list_filter = ("is_read", "created_at")
    readonly_fields = ("name", "email", "phone", "subject", "message", "created_at")

    def has_add_permission(self, request):
        return False


@admin.register(OfficeLocation)
class OfficeLocationAdmin(admin.ModelAdmin):
    list_display = ("label", "city", "country", "display_order", "is_active")
    list_editable = ("display_order", "is_active")
    search_fields = ("label", "address", "city")
    list_filter = ("is_active", "country")
