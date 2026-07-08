from django.db import migrations

# The company profile mentions representative offices in these cities but
# gives no street-level address for them — "Representative Office" is used
# as an honest label rather than inventing a fake street address.
REPRESENTATIVE_CITIES = [
    {"city": "Kano", "state": "Kano State", "display_order": 2},
    {"city": "Zamfara", "state": "Zamfara State", "display_order": 3},
    {"city": "Sokoto", "state": "Sokoto State", "display_order": 4},
    {"city": "Abuja", "state": "FCT", "display_order": 5},
]


def seed_data(apps, schema_editor):
    OfficeLocation = apps.get_model("contact", "OfficeLocation")

    # Fill in the real street address/phone for the Zaria HQ, now that the
    # company profile has provided them.
    OfficeLocation.objects.filter(label="Head Office", city="Zaria").update(
        address="NO 5 Old Danmagaji Market, Wusasa Junction",
        phone="+234-8021088581",
    )

    for entry in REPRESENTATIVE_CITIES:
        OfficeLocation.objects.create(
            label=f"{entry['city']} Representative Office",
            address="Representative Office",
            city=entry["city"],
            state=entry["state"],
            country="Nigeria",
            display_order=entry["display_order"],
        )


def remove_data(apps, schema_editor):
    OfficeLocation = apps.get_model("contact", "OfficeLocation")
    OfficeLocation.objects.filter(
        city__in=[e["city"] for e in REPRESENTATIVE_CITIES],
        address="Representative Office",
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("contact", "0002_seed_head_office"),
    ]

    operations = [
        migrations.RunPython(seed_data, remove_data),
    ]
