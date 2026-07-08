from django.db import migrations

CATEGORIES = [
    {"name": "Company News", "slug": "company-news", "display_order": 1},
    {"name": "Technology", "slug": "technology", "display_order": 2},
    {"name": "Fintech", "slug": "fintech", "display_order": 3},
    {"name": "Industry Insights", "slug": "industry-insights", "display_order": 4},
]


def seed_data(apps, schema_editor):
    BlogCategory = apps.get_model("blog", "BlogCategory")
    for category in CATEGORIES:
        BlogCategory.objects.create(**category)


def remove_data(apps, schema_editor):
    BlogCategory = apps.get_model("blog", "BlogCategory")
    BlogCategory.objects.filter(slug__in=[c["slug"] for c in CATEGORIES]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("blog", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_data, remove_data),
    ]
