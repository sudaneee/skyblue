from django.db import migrations

WHY_CHOOSE_US_FEATURES = [
    {
        "icon": "bi-award",
        "title": "Proven Expertise",
        "description": "PLACEHOLDER — replace with real copy: our team's track record delivering software and fintech infrastructure.",
        "display_order": 1,
    },
    {
        "icon": "bi-people",
        "title": "Client-Centered Approach",
        "description": "PLACEHOLDER — replace with real copy: how we partner with clients from discovery through support.",
        "display_order": 2,
    },
    {
        "icon": "bi-shield-check",
        "title": "Secure & Scalable Solutions",
        "description": "PLACEHOLDER — replace with real copy: our engineering standards for security and scale.",
        "display_order": 3,
    },
    {
        "icon": "bi-geo-alt",
        "title": "Local Presence, Global Standards",
        "description": "PLACEHOLDER — replace with real copy: based in Zaria, building to international quality benchmarks.",
        "display_order": 4,
    },
]

COMPANY_STATISTICS = [
    {"label": "Years of Experience", "value": 10, "suffix": "+", "display_order": 1},
    {"label": "Happy Clients", "value": 50, "suffix": "+", "display_order": 2},
    {"label": "Projects Delivered", "value": 120, "suffix": "+", "display_order": 3},
    {"label": "Team Members", "value": 20, "suffix": "+", "display_order": 4},
]


def seed_data(apps, schema_editor):
    WhyChooseUsFeature = apps.get_model("pages", "WhyChooseUsFeature")
    CompanyStatistic = apps.get_model("pages", "CompanyStatistic")

    for feature in WHY_CHOOSE_US_FEATURES:
        WhyChooseUsFeature.objects.create(**feature)

    for stat in COMPANY_STATISTICS:
        CompanyStatistic.objects.create(**stat)


def remove_data(apps, schema_editor):
    WhyChooseUsFeature = apps.get_model("pages", "WhyChooseUsFeature")
    CompanyStatistic = apps.get_model("pages", "CompanyStatistic")
    WhyChooseUsFeature.objects.filter(
        title__in=[f["title"] for f in WHY_CHOOSE_US_FEATURES]
    ).delete()
    CompanyStatistic.objects.filter(
        label__in=[s["label"] for s in COMPANY_STATISTICS]
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("pages", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_data, remove_data),
    ]
