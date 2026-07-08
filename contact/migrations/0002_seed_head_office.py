from django.db import migrations


def seed_data(apps, schema_editor):
    OfficeLocation = apps.get_model("contact", "OfficeLocation")
    OfficeLocation.objects.create(
        label="Head Office",
        address="Zaria",
        city="Zaria",
        state="Kaduna State",
        country="Nigeria",
        email="info@skybluetech.ng",
        display_order=1,
    )


def remove_data(apps, schema_editor):
    OfficeLocation = apps.get_model("contact", "OfficeLocation")
    OfficeLocation.objects.filter(label="Head Office", city="Zaria").delete()


class Migration(migrations.Migration):

    dependencies = [
        ("contact", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_data, remove_data),
    ]
