from django.db import models

from core.models import OrderableModel, PublishableModel, TimeStampedModel


class ContactSubmission(TimeStampedModel):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    is_read = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Contact Submission"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.subject or self.message[:40]}"


class OfficeLocation(TimeStampedModel, OrderableModel, PublishableModel):
    label = models.CharField(max_length=100, default="Head Office")
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100, default="Nigeria")
    phone = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)
    map_embed_url = models.URLField(
        blank=True,
        help_text="Optional Google Maps embed URL for this location.",
    )

    class Meta(OrderableModel.Meta):
        verbose_name = "Office Location"

    def __str__(self):
        return f"{self.label} — {self.city}" if self.city else self.label
