from django.db import models
from django_ckeditor_5.fields import CKEditor5Field
from solo.models import SingletonModel

from core.models import OrderableModel, PublishableModel, TimeStampedModel


class HomePageContent(SingletonModel):
    """Editable content for the homepage sections that don't belong to their
    own app yet (Hero, About, Why Choose Us, Stats). Section visibility
    toggles let future phases (Leadership, Products, Portfolio, ...) turn a
    homepage section on the moment their app is ready, with no code change.
    """

    # Hero
    hero_headline = models.CharField(
        max_length=150,
        default="Engineering Nigeria's Digital Future",
    )
    hero_subtitle = models.TextField(
        default=(
            "Skyblue Technology designs, builds, and scales digital products "
            "and fintech infrastructure for ambitious organizations across "
            "Nigeria and beyond."
        ),
    )
    hero_background_image = models.ImageField(
        upload_to="homepage/", blank=True, null=True,
        help_text="Optional. Falls back to a brand gradient if left empty.",
    )
    primary_cta_text = models.CharField(max_length=50, default="Explore Our Services")
    primary_cta_url = models.CharField(max_length=255, default="#services")
    secondary_cta_text = models.CharField(max_length=50, default="Contact Us", blank=True)
    secondary_cta_url = models.CharField(max_length=255, default="/contact/", blank=True)

    # About
    about_heading = models.CharField(max_length=150, default="About Skyblue Technology")
    about_body = CKEditor5Field(
        default=(
            "Headquartered in Zaria, Kaduna State, Skyblue Technology partners "
            "with organizations to design, build, and support software that "
            "holds up under real-world use — from corporate digital "
            "presence to fintech-grade payment infrastructure."
        ),
    )
    about_image = models.ImageField(upload_to="homepage/", blank=True, null=True)

    # Why Choose Us
    why_heading = models.CharField(max_length=150, default="Why Choose Us")
    why_subtitle = models.CharField(
        max_length=255,
        default="What sets our work apart.",
        blank=True,
    )

    # Stats
    stats_heading = models.CharField(max_length=150, default="Skyblue Technology in Numbers", blank=True)

    # Homepage section toggles for apps built in later phases
    show_leadership = models.BooleanField(default=True)
    show_services = models.BooleanField(default=True)
    show_products = models.BooleanField(default=True)
    show_portfolio = models.BooleanField(default=True)
    show_industries = models.BooleanField(default=True)
    show_testimonials = models.BooleanField(default=True)
    show_clients = models.BooleanField(default=True)
    show_blog = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Homepage Content"

    def __str__(self):
        return "Homepage Content"


class WhyChooseUsFeature(TimeStampedModel, OrderableModel, PublishableModel):
    icon = models.CharField(
        max_length=50,
        default="bi-shield-check",
        help_text="Bootstrap Icons class name, e.g. 'bi-shield-check'.",
    )
    title = models.CharField(max_length=100)
    description = models.TextField()

    class Meta(OrderableModel.Meta):
        verbose_name = "Why Choose Us Feature"

    def __str__(self):
        return self.title


class CompanyStatistic(TimeStampedModel, OrderableModel, PublishableModel):
    label = models.CharField(max_length=100)
    value = models.PositiveIntegerField(help_text="Numeric value only, e.g. 10, 50, 120.")
    suffix = models.CharField(max_length=5, default="+", blank=True)

    class Meta(OrderableModel.Meta):
        verbose_name = "Company Statistic"

    def __str__(self):
        return f"{self.label}: {self.value}{self.suffix}"
