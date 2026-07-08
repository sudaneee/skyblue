from django.db import models
from django.urls import reverse
from django_ckeditor_5.fields import CKEditor5Field

from core.models import OrderableModel, PublishableModel, SEOModel, TimeStampedModel


class Product(TimeStampedModel, OrderableModel, PublishableModel, SEOModel):
    STATUS_COMING_SOON = "coming_soon"
    STATUS_BETA = "beta"
    STATUS_LIVE = "live"
    STATUS_CHOICES = [
        (STATUS_COMING_SOON, "Coming Soon"),
        (STATUS_BETA, "Beta"),
        (STATUS_LIVE, "Live"),
    ]

    name = models.CharField(max_length=150)
    logo = models.ImageField(upload_to="products/", blank=True, null=True)
    short_description = models.CharField(
        max_length=255,
        help_text="Shown on product cards (homepage spotlight and list page).",
    )
    full_description = CKEditor5Field(help_text="Shown on the product's own detail page.")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_COMING_SOON)

    class Meta(OrderableModel.Meta):
        verbose_name = "Product"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("products:product_detail", kwargs={"slug": self.slug})


class ProductFeature(TimeStampedModel, OrderableModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="features")
    icon = models.CharField(
        max_length=50,
        default="bi-check-circle",
        help_text="Bootstrap Icons class name, e.g. 'bi-check-circle'.",
    )
    title = models.CharField(max_length=150)
    description = models.CharField(max_length=255, blank=True)

    class Meta(OrderableModel.Meta):
        verbose_name = "Product Feature"

    def __str__(self):
        return f"{self.product.name} — {self.title}"


class ProductBenefit(TimeStampedModel, OrderableModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="benefits")
    icon = models.CharField(
        max_length=50,
        default="bi-graph-up-arrow",
        help_text="Bootstrap Icons class name, e.g. 'bi-graph-up-arrow'.",
    )
    title = models.CharField(max_length=150)
    description = models.CharField(max_length=255, blank=True)

    class Meta(OrderableModel.Meta):
        verbose_name = "Product Benefit"

    def __str__(self):
        return f"{self.product.name} — {self.title}"


class ProductScreenshot(TimeStampedModel, OrderableModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="screenshots")
    image = models.ImageField(upload_to="products/screenshots/")
    caption = models.CharField(max_length=150, blank=True)

    class Meta(OrderableModel.Meta):
        verbose_name = "Product Screenshot"

    def __str__(self):
        return f"{self.product.name} — screenshot {self.display_order}"
