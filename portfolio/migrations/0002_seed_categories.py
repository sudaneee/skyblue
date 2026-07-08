from django.db import migrations

CATEGORIES = [
    {"name": "Web Development", "slug": "web-development", "display_order": 1},
    {"name": "Fintech", "slug": "fintech", "display_order": 2},
    {"name": "Mobile Apps", "slug": "mobile-apps", "display_order": 3},
    {"name": "Enterprise Software", "slug": "enterprise-software", "display_order": 4},
]


def seed_data(apps, schema_editor):
    ProjectCategory = apps.get_model("portfolio", "ProjectCategory")
    for category in CATEGORIES:
        ProjectCategory.objects.create(**category)


def remove_data(apps, schema_editor):
    ProjectCategory = apps.get_model("portfolio", "ProjectCategory")
    ProjectCategory.objects.filter(slug__in=[c["slug"] for c in CATEGORIES]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("portfolio", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_data, remove_data),
    ]
