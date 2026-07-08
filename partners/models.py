from django.db import models

from core.models import OrderableModel, PublishableModel, TimeStampedModel


class Partner(TimeStampedModel, OrderableModel, PublishableModel):
    name = models.CharField(max_length=150)
    logo = models.ImageField(upload_to="partners/")
    website_url = models.URLField(blank=True)
    partner_type = models.CharField(
        max_length=100, blank=True,
        help_text="e.g. 'Technology Partner', 'Payment Partner'.",
    )

    class Meta(OrderableModel.Meta):
        verbose_name = "Partner"

    def __str__(self):
        return self.name
