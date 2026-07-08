from django.contrib import admin

from .models import JobPosting


@admin.register(JobPosting)
class JobPostingAdmin(admin.ModelAdmin):
    list_display = ("title", "department", "location", "employment_type", "posted_date", "closing_date", "display_order", "is_active")
    list_editable = ("display_order", "is_active")
    search_fields = ("title", "department", "description")
    list_filter = ("employment_type", "is_active", "department")
    prepopulated_fields = {"slug": ("title",)}
    fieldsets = (
        (None, {
            "fields": ("title", "slug", "department", "location", "employment_type"),
        }),
        ("Role Details", {
            "fields": ("description", "requirements", "closing_date"),
        }),
        ("Display", {
            "fields": ("display_order", "is_active"),
        }),
        ("SEO", {
            "classes": ("collapse",),
            "fields": ("meta_title", "meta_description", "og_image", "keywords"),
        }),
    )
