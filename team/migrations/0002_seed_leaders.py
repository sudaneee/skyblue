from django.db import migrations

LEADERS = [
    {
        "name": "Engr. Usman Ibrahim",
        "position": "Chief Executive Officer",
        "bio": "Bio pending — update once the company profile is available.",
        "specialization": "",
        "display_order": 1,
    },
    {
        "name": "Ismail Abbas",
        "position": "Technical Partner",
        "bio": "Bio pending — update once the company profile is available.",
        "specialization": "",
        "display_order": 2,
    },
    {
        "name": "Yusuf Musa",
        "position": "Business Intelligence Partner",
        "bio": "Bio pending — update once the company profile is available.",
        "specialization": "",
        "display_order": 3,
    },
]


def seed_data(apps, schema_editor):
    Leader = apps.get_model("team", "Leader")
    for leader in LEADERS:
        Leader.objects.create(**leader)


def remove_data(apps, schema_editor):
    Leader = apps.get_model("team", "Leader")
    Leader.objects.filter(name__in=[l["name"] for l in LEADERS]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("team", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_data, remove_data),
    ]
