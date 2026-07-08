from django.db import models

from core.models import OrderableModel, PublishableModel, TimeStampedModel


class Industry(TimeStampedModel, OrderableModel, PublishableModel):
    name = models.CharField(max_length=100)
    icon = models.CharField(
        max_length=50,
        default="bi-briefcase",
        help_text="Bootstrap Icons class name, e.g. 'bi-briefcase'.",
    )
    description = models.CharField(max_length=255, blank=True)

    class Meta(OrderableModel.Meta):
        verbose_name = "Industry"
        verbose_name_plural = "Industries"

    def __str__(self):
        return self.name
