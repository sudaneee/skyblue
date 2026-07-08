from django.db import migrations

INDUSTRIES = [
    {
        "icon": "bi-bank2",
        "name": "Fintech & Banking",
        "description": "PLACEHOLDER — confirm and replace with your real industry focus.",
        "display_order": 1,
    },
    {
        "icon": "bi-building",
        "name": "Government & Public Sector",
        "description": "PLACEHOLDER — confirm and replace with your real industry focus.",
        "display_order": 2,
    },
    {
        "icon": "bi-mortarboard",
        "name": "Education",
        "description": "PLACEHOLDER — confirm and replace with your real industry focus.",
        "display_order": 3,
    },
    {
        "icon": "bi-heart-pulse",
        "name": "Healthcare",
        "description": "PLACEHOLDER — confirm and replace with your real industry focus.",
        "display_order": 4,
    },
    {
        "icon": "bi-flower1",
        "name": "Agriculture",
        "description": "PLACEHOLDER — confirm and replace with your real industry focus.",
        "display_order": 5,
    },
    {
        "icon": "bi-cart3",
        "name": "Retail & E-commerce",
        "description": "PLACEHOLDER — confirm and replace with your real industry focus.",
        "display_order": 6,
    },
]


def seed_data(apps, schema_editor):
    Industry = apps.get_model("industries", "Industry")
    for industry in INDUSTRIES:
        Industry.objects.create(**industry)


def remove_data(apps, schema_editor):
    Industry = apps.get_model("industries", "Industry")
    Industry.objects.filter(name__in=[i["name"] for i in INDUSTRIES]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("industries", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_data, remove_data),
    ]
