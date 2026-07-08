from django.db import models

from core.models import OrderableModel, PublishableModel, TimeStampedModel


class Client(TimeStampedModel, OrderableModel, PublishableModel):
    name = models.CharField(max_length=150)
    logo = models.ImageField(upload_to="clients/")
    website_url = models.URLField(blank=True)

    class Meta(OrderableModel.Meta):
        verbose_name = "Client"

    def __str__(self):
        return self.name
