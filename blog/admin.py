from django.contrib import admin
from django.utils.html import format_html

from .models import BlogCategory, BlogTag, Post


@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "display_order")
    list_editable = ("display_order",)
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)


@admin.register(BlogTag)
class BlogTagAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("image_thumb", "title", "category", "author_name", "published_at", "is_featured", "is_active")
    list_editable = ("is_featured", "is_active")
    search_fields = ("title", "excerpt", "content")
    list_filter = ("category", "is_active", "is_featured")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("tags",)
    readonly_fields = ("image_preview",)
    date_hierarchy = "published_at"
    fieldsets = (
        (None, {
            "fields": ("title", "slug", "category", "tags", "author_name", "excerpt", "content"),
        }),
        ("Featured Image", {
            "fields": ("featured_image", "image_preview"),
        }),
        ("Publishing", {
            "fields": ("published_at", "is_featured", "is_active"),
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
