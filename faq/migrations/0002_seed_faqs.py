from django.db import migrations

FAQS = [
    {
        "question": "How can I contact Skyblue Technology?",
        "answer": (
            "You can reach us at info@skybluetech.ng or through our Contact "
            "page. We are headquartered in Zaria, Kaduna State, Nigeria."
        ),
        "display_order": 1,
    },
    {
        "question": "What is SkyCollect?",
        "answer": (
            "SkyCollect is a payment orchestration and digital collections "
            "platform developed by Skyblue Technology. It enables "
            "organizations to collect payments, manage virtual accounts, "
            "reconcile payments, generate reports, automate settlements, "
            "manage customers, and integrate with payment providers. Visit "
            "our Products page to learn more."
        ),
        "display_order": 2,
    },
    {
        "question": "Do you offer custom software development?",
        "answer": (
            "Yes — software and web development is one of our core "
            "services. Visit our Services page for the full list of what "
            "we offer."
        ),
        "display_order": 3,
    },
    {
        "question": "Where is Skyblue Technology located?",
        "answer": "Skyblue Technology is headquartered in Zaria, Kaduna State, Nigeria.",
        "display_order": 4,
    },
]


def seed_data(apps, schema_editor):
    FAQ = apps.get_model("faq", "FAQ")
    for faq in FAQS:
        FAQ.objects.create(**faq)


def remove_data(apps, schema_editor):
    FAQ = apps.get_model("faq", "FAQ")
    FAQ.objects.filter(question__in=[f["question"] for f in FAQS]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("faq", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_data, remove_data),
    ]
