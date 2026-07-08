from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from core.models import OrderableModel, PublishableModel, TimeStampedModel


class Testimonial(TimeStampedModel, OrderableModel, PublishableModel):
    client_name = models.CharField(max_length=150)
    client_position = models.CharField(max_length=150, blank=True)
    client_company = models.CharField(max_length=150, blank=True)
    photo = models.ImageField(upload_to="testimonials/", blank=True, null=True)
    quote = models.TextField()
    rating = models.PositiveSmallIntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )

    class Meta(OrderableModel.Meta):
        verbose_name = "Testimonial"

    def __str__(self):
        return f"{self.client_name} — {self.client_company}" if self.client_company else self.client_name

    @property
    def star_range(self):
        return range(self.rating)
