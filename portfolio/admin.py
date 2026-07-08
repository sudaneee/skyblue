from django.contrib import admin
from django.utils.html import format_html

from .models import Project, ProjectCategory, ProjectGalleryImage, Technology


class ProjectGalleryImageInline(admin.TabularInline):
    model = ProjectGalleryImage
    extra = 1
    fields = ("image", "caption", "display_order")


@admin.register(ProjectCategory)
class ProjectCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "display_order")
    list_editable = ("display_order",)
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)


@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("image_thumb", "title", "client", "category", "completion_date", "display_order", "is_featured", "is_active")
    list_editable = ("display_order", "is_featured", "is_active")
    search_fields = ("title", "client", "description")
    list_filter = ("category", "is_active", "is_featured")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("technologies",)
    readonly_fields = ("image_preview",)
    inlines = [ProjectGalleryImageInline]
    fieldsets = (
        (None, {
            "fields": ("title", "slug", "client", "category", "description"),
        }),
        ("Details", {
            "fields": ("technologies", "completion_date", "project_url"),
        }),
        ("Featured Image", {
            "fields": ("featured_image", "image_preview"),
        }),
        ("Display", {
            "fields": ("display_order", "is_featured", "is_active"),
        }),
        ("SEO", {
            "classes": ("collapse",),
            "fields": ("meta_title", "meta_description", "og_image", "keywords"),
        }),
    )

    def image_thumb(self, obj):
        if obj.featured_image:
            return format_html('<img src="{}" style="height:36px;width:56px;object-fit:cover;border-radius:.25rem;" />', obj.featured_image.url)
        return "-"
    image_thumb.short_description = "Image"

    def image_preview(self, obj):
        if obj.featured_image:
            return format_html('<img src="{}" style="max-height:150px;border-radius:.5rem;" />', obj.featured_image.url)
        return "-"
    image_preview.short_description = "Image Preview"
