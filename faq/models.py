from django.db import models

from core.models import OrderableModel, PublishableModel, TimeStampedModel


class FAQ(TimeStampedModel, OrderableModel, PublishableModel):
    question = models.CharField(max_length=255)
    answer = models.TextField()
    category = models.CharField(
        max_length=100, blank=True,
        help_text="Optional grouping label, e.g. 'General', 'Services', 'Products'.",
    )

    class Meta(OrderableModel.Meta):
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"

    def __str__(self):
        return self.question
