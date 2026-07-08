from django.db import models
from django.urls import reverse
from django_ckeditor_5.fields import CKEditor5Field

from core.models import OrderableModel, PublishableModel, SEOModel, TimeStampedModel


class Service(TimeStampedModel, OrderableModel, PublishableModel, SEOModel):
    icon = models.CharField(
        max_length=50,
        default="bi-gear",
        help_text="Bootstrap Icons class name, e.g. 'bi-gear'.",
    )
    title = models.CharField(max_length=150)
    short_description = models.CharField(
        max_length=255,
        help_text="Shown on service cards (homepage and list page).",
    )
    full_description = CKEditor5Field(help_text="Shown on the service's own detail page.")
    banner_image = models.ImageField(upload_to="services/", blank=True, null=True)

    class Meta(OrderableModel.Meta):
        verbose_name = "Service"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("services:service_detail", kwargs={"slug": self.slug})


class ServiceGalleryImage(TimeStampedModel, OrderableModel):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name="gallery")
    image = models.ImageField(upload_to="services/gallery/")
    caption = models.CharField(max_length=150, blank=True)

    class Meta(OrderableModel.Meta):
        verbose_name = "Service Gallery Image"

    def __str__(self):
        return f"{self.service.title} — image {self.display_order}"
