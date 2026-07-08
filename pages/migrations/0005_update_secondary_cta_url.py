from django.db import migrations


def update_cta_url(apps, schema_editor):
    HomePageContent = apps.get_model("pages", "HomePageContent")
    HomePageContent.objects.filter(secondary_cta_url="#contact").update(secondary_cta_url="/contact/")


def revert_cta_url(apps, schema_editor):
    HomePageContent = apps.get_model("pages", "HomePageContent")
    HomePageContent.objects.filter(secondary_cta_url="/contact/").update(secondary_cta_url="#contact")


class Migration(migrations.Migration):

    dependencies = [
        ("pages", "0004_alter_homepagecontent_secondary_cta_url"),
    ]

    operations = [
        migrations.RunPython(update_cta_url, revert_cta_url),
    ]
