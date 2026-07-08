from django.db import models

from core.models import OrderableModel, PublishableModel, TimeStampedModel


class Leader(TimeStampedModel, OrderableModel, PublishableModel):
    name = models.CharField(max_length=150)
    position = models.CharField(max_length=150)
    photo = models.ImageField(upload_to="team/", blank=True, null=True)
    bio = models.TextField(help_text="Short biography shown on the homepage leadership card.")
    specialization = models.CharField(max_length=150, blank=True)
    email = models.EmailField(blank=True)
    linkedin_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)

    class Meta(OrderableModel.Meta):
        verbose_name = "Leader"

    def __str__(self):
        return f"{self.name} — {self.position}"
