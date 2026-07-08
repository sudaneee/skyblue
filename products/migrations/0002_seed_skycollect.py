from django.db import migrations

FEATURES = [
    {"icon": "bi-credit-card-2-front", "title": "Collect Payments", "display_order": 1},
    {"icon": "bi-bank", "title": "Manage Virtual Accounts", "display_order": 2},
    {"icon": "bi-arrow-left-right", "title": "Reconcile Payments", "display_order": 3},
    {"icon": "bi-bar-chart-line", "title": "Generate Reports", "display_order": 4},
    {"icon": "bi-gear-wide-connected", "title": "Automate Settlements", "display_order": 5},
    {"icon": "bi-people", "title": "Manage Customers", "display_order": 6},
    {"icon": "bi-plug", "title": "Integrate With Payment Providers", "display_order": 7},
]

BENEFITS = [
    {
        "icon": "bi-lightning-charge",
        "title": "PLACEHOLDER — Faster Settlements",
        "description": "PLACEHOLDER — confirm and replace with a real, measurable benefit claim.",
        "display_order": 1,
    },
    {
        "icon": "bi-shield-check",
        "title": "PLACEHOLDER — Fewer Reconciliation Errors",
        "description": "PLACEHOLDER — confirm and replace with a real, measurable benefit claim.",
        "display_order": 2,
    },
    {
        "icon": "bi-columns-gap",
        "title": "PLACEHOLDER — One Dashboard for All Payment Channels",
        "description": "PLACEHOLDER — confirm and replace with a real, measurable benefit claim.",
        "display_order": 3,
    },
]


def seed_data(apps, schema_editor):
    Product = apps.get_model("products", "Product")
    ProductFeature = apps.get_model("products", "ProductFeature")
    ProductBenefit = apps.get_model("products", "ProductBenefit")

    product = Product.objects.create(
        slug="skycollect",
        name="SkyCollect",
        short_description=(
            "A payment orchestration and digital collections platform for "
            "collecting payments, managing virtual accounts, and automating "
            "reconciliation and settlements."
        ),
        full_description=(
            "SkyCollect is a payment orchestration and digital collections "
            "platform developed by Skyblue Technology. It enables "
            "organizations to collect payments, manage virtual accounts, "
            "reconcile payments, generate reports, automate settlements, "
            "manage customers, and integrate with payment providers."
        ),
        status="coming_soon",
        is_featured=True,
        display_order=1,
    )

    for feature in FEATURES:
        ProductFeature.objects.create(product=product, **feature)

    for benefit in BENEFITS:
        ProductBenefit.objects.create(product=product, **benefit)


def remove_data(apps, schema_editor):
    Product = apps.get_model("products", "Product")
    Product.objects.filter(slug="skycollect").delete()


class Migration(migrations.Migration):

    dependencies = [
        ("products", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_data, remove_data),
    ]
