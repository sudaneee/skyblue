from django.db import models
from django.urls import reverse
from django.utils import timezone
from django_ckeditor_5.fields import CKEditor5Field

from core.models import PublishableModel, SEOModel, TimeStampedModel


class BlogCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Blog Category"
        verbose_name_plural = "Blog Categories"
        ordering = ["display_order"]

    def __str__(self):
        return self.name


class BlogTag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        verbose_name = "Blog Tag"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Post(TimeStampedModel, PublishableModel, SEOModel):
    title = models.CharField(max_length=200)
    excerpt = models.CharField(
        max_length=255,
        help_text="Short summary shown on post cards (list page and homepage).",
    )
    content = CKEditor5Field(help_text="Full article body.")
    featured_image = models.ImageField(upload_to="blog/", blank=True, null=True)
    category = models.ForeignKey(
        BlogCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name="posts",
    )
    tags = models.ManyToManyField(BlogTag, blank=True, related_name="posts")
    author_name = models.CharField(max_length=150, default="Skyblue Technology Team", blank=True)
    published_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = "Post"
        ordering = ["-published_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("blog:post_detail", kwargs={"slug": self.slug})
