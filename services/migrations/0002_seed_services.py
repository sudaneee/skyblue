from django.db import migrations
from django.utils.text import slugify

SERVICES = [
    {
        "icon": "bi-code-slash",
        "title": "Web & Software Development",
        "short_description": "PLACEHOLDER — confirm and replace with your real offering description.",
        "full_description": "PLACEHOLDER — replace with the full description of this service once confirmed.",
        "display_order": 1,
        "is_featured": True,
    },
    {
        "icon": "bi-credit-card",
        "title": "Fintech & Payment Solutions",
        "short_description": "PLACEHOLDER — confirm and replace with your real offering description.",
        "full_description": "PLACEHOLDER — replace with the full description of this service once confirmed.",
        "display_order": 2,
        "is_featured": True,
    },
    {
        "icon": "bi-diagram-3",
        "title": "IT Consulting & Systems Integration",
        "short_description": "PLACEHOLDER — confirm and replace with your real offering description.",
        "full_description": "PLACEHOLDER — replace with the full description of this service once confirmed.",
        "display_order": 3,
        "is_featured": False,
    },
    {
        "icon": "bi-cloud-arrow-up",
        "title": "Cloud & DevOps Services",
        "short_description": "PLACEHOLDER — confirm and replace with your real offering description.",
        "full_description": "PLACEHOLDER — replace with the full description of this service once confirmed.",
        "display_order": 4,
        "is_featured": False,
    },
]


def seed_data(apps, schema_editor):
    Service = apps.get_model("services", "Service")
    for service in SERVICES:
        Service.objects.create(slug=slugify(service["title"]), **service)


def remove_data(apps, schema_editor):
    Service = apps.get_model("services", "Service")
    Service.objects.filter(title__in=[s["title"] for s in SERVICES]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("services", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_data, remove_data),
    ]
