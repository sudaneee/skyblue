from django.db import models
from django.urls import reverse
from django_ckeditor_5.fields import CKEditor5Field

from core.models import OrderableModel, PublishableModel, SEOModel, TimeStampedModel


class ProjectCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Project Category"
        verbose_name_plural = "Project Categories"
        ordering = ["display_order"]

    def __str__(self):
        return self.name


class Technology(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        verbose_name = "Technology"
        verbose_name_plural = "Technologies"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Project(TimeStampedModel, OrderableModel, PublishableModel, SEOModel):
    title = models.CharField(max_length=150)
    client = models.CharField(max_length=150, blank=True)
    category = models.ForeignKey(
        ProjectCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name="projects",
    )
    description = CKEditor5Field(help_text="Full case study shown on the project's detail page.")
    technologies = models.ManyToManyField(Technology, blank=True, related_name="projects")
    completion_date = models.DateField(blank=True, null=True)
    featured_image = models.ImageField(upload_to="portfolio/", blank=True, null=True)
    project_url = models.URLField(blank=True)

    class Meta(OrderableModel.Meta):
        verbose_name = "Project"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("portfolio:project_detail", kwargs={"slug": self.slug})


class ProjectGalleryImage(TimeStampedModel, OrderableModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="gallery")
    image = models.ImageField(upload_to="portfolio/gallery/")
    caption = models.CharField(max_length=150, blank=True)

    class Meta(OrderableModel.Meta):
        verbose_name = "Project Gallery Image"

    def __str__(self):
        return f"{self.project.title} — image {self.display_order}"
