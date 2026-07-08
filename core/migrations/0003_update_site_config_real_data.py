from django.db import migrations


def update_config(apps, schema_editor):
    SiteConfiguration = apps.get_model("core", "SiteConfiguration")
    config = SiteConfiguration.objects.first()
    if not config:
        return
    config.tagline = "ICT Development, Supply & Consultancy"
    config.short_description = (
        "Skyblue Technology is a leading ICT company providing world-class "
        "Information and Communication Technology products and services to "
        "companies, individuals, organizations, and institutions across "
        "Nigeria and beyond."
    )
    config.footer_about_text = config.short_description
    config.email = "info@skybluetech.ng"
    config.phone = "+234-8021088581"
    config.phone_secondary = "+234-7038314168"
    config.address = "NO 5 Old Danmagaji Market, Wusasa Junction, Zaria, Kaduna State, Nigeria"
    config.save()


def revert_config(apps, schema_editor):
    # Not reversible to prior placeholder text — no-op.
    pass


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0002_content_editors_group"),
    ]

    operations = [
        migrations.RunPython(update_config, revert_config),
    ]
