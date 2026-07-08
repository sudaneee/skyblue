from django.db import migrations

OLD_FEATURE_TITLES = [
    "Proven Expertise",
    "Client-Centered Approach",
    "Secure & Scalable Solutions",
    "Local Presence, Global Standards",
]

REAL_VALUES = [
    {
        "icon": "bi-shield-check",
        "title": "Integrity",
        "description": "We ensure honest, transparent dealings with every client we work with.",
        "display_order": 1,
    },
    {
        "icon": "bi-lightbulb",
        "title": "Professionalism",
        "description": "We ensure innovation in product and service provision, so our clients always work with the latest, up-to-date technology.",
        "display_order": 2,
    },
    {
        "icon": "bi-graph-up-arrow",
        "title": "Effectiveness",
        "description": "We ensure our services are valuable, effective, and efficient.",
        "display_order": 3,
    },
    {
        "icon": "bi-clock-history",
        "title": "Timeliness",
        "description": "We ensure we meet deadlines in discharging our assigned duties, so clients get their service on time without compromising on quality.",
        "display_order": 4,
    },
]

NEW_ABOUT_HEADING = "About Skyblue Technology"
NEW_ABOUT_BODY = (
    "<p>Skyblue Technology Ltd was founded in 2016 with a clear emphasis on "
    "software development, website design, graphic design, network "
    "installation, hardware/software supply, digital marketing, and IT "
    "consultancy. In 2022, the company was officially registered as a "
    "Limited company.</p>"
    "<p>We are one of the leading ICT companies providing world-class "
    "Information and Communication Technology (ICT) products and services "
    "to companies, individuals, organizations, and institutions across "
    "Nigeria and beyond. Our headquarters is in Zaria, Kaduna State, with "
    "representative offices in Kano, Zamfara, Sokoto, and Abuja.</p>"
)


def update_data(apps, schema_editor):
    HomePageContent = apps.get_model("pages", "HomePageContent")
    WhyChooseUsFeature = apps.get_model("pages", "WhyChooseUsFeature")
    CompanyStatistic = apps.get_model("pages", "CompanyStatistic")

    home = HomePageContent.objects.first()
    if home:
        home.about_heading = NEW_ABOUT_HEADING
        home.about_body = NEW_ABOUT_BODY
        home.why_heading = "Our Values"
        home.why_subtitle = "The principles that guide every project we deliver."
        home.save()

    WhyChooseUsFeature.objects.filter(title__in=OLD_FEATURE_TITLES).delete()
    for feature in REAL_VALUES:
        WhyChooseUsFeature.objects.create(**feature)

    # Real employee count from the company profile (25-30 staff) replaces
    # the earlier placeholder figure.
    CompanyStatistic.objects.filter(label="Team Members").update(value=25)


def revert_data(apps, schema_editor):
    WhyChooseUsFeature = apps.get_model("pages", "WhyChooseUsFeature")
    WhyChooseUsFeature.objects.filter(
        title__in=[v["title"] for v in REAL_VALUES]
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("pages", "0005_update_secondary_cta_url"),
    ]

    operations = [
        migrations.RunPython(update_data, revert_data),
    ]
