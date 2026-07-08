from django.db import migrations

NEW_BIO = (
    "Engr. Usman Ibrahim has more than 7 years of experience in ICT, with a "
    "strong background in cloud systems, internet and networking, systems "
    "analysis, data centers, and IT infrastructure. He has been the key "
    "personnel behind many of Skyblue Technology's projects and took part "
    "in developing most of our products. He is innovative and creative."
)


def update_data(apps, schema_editor):
    Leader = apps.get_model("team", "Leader")
    Leader.objects.filter(name="Engr. Usman Ibrahim").update(
        bio=NEW_BIO,
        specialization="Cloud Systems, IT Infrastructure & Network Engineering",
        email="usmanibrahim@skybluetech.ng",
    )


def revert_data(apps, schema_editor):
    # Not reversible to prior placeholder text — no-op.
    pass


class Migration(migrations.Migration):

    dependencies = [
        ("team", "0002_seed_leaders"),
    ]

    operations = [
        migrations.RunPython(update_data, revert_data),
    ]
