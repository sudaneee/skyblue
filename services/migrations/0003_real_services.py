from django.db import migrations
from django.utils.text import slugify

OLD_PLACEHOLDER_TITLES = [
    "Web & Software Development",
    "Fintech & Payment Solutions",
    "IT Consulting & Systems Integration",
    "Cloud & DevOps Services",
]

REAL_SERVICES = [
    {
        "icon": "bi-code-slash",
        "title": "Software Development",
        "short_description": "Standalone and web-based software built to manage your day-to-day transactions and activities.",
        "full_description": (
            "We develop software of your choice that your organization, "
            "company, or institution might be in need of. We have "
            "professional staff in software development, either standalone "
            "software or web-based software, to manage your day-to-day "
            "transactions and activities. We develop inventory systems, "
            "point-of-sale software, databases, electronic learning "
            "systems, student management systems, and more."
        ),
        "display_order": 1,
        "is_featured": True,
    },
    {
        "icon": "bi-window",
        "title": "Web Designing and Development",
        "short_description": "World-class websites that expose your brand to the world for wide recognition.",
        "full_description": (
            "We develop world-class websites for your company so that you "
            "can expose your brand to the world for wide recognition. We "
            "build both static and dynamic websites tailored to meet and "
            "suit your needs as our client."
        ),
        "display_order": 2,
        "is_featured": True,
    },
    {
        "icon": "bi-hdd-network",
        "title": "Network Design and Installation",
        "short_description": "LAN and WAN installation with ongoing network support.",
        "full_description": (
            "We install Local Area Networks (LAN) as well as Wide Area "
            "Networks (WAN) for different organizations, institutions, "
            "companies, or individuals. We provide 24-hour network support "
            "services to companies we have installed our networks for, to "
            "make sure the network they are using is up and running."
        ),
        "display_order": 3,
        "is_featured": True,
    },
    {
        "icon": "bi-globe2",
        "title": "Domain Name Registration",
        "short_description": "Domain registration so your company or organization can establish its presence online.",
        "full_description": (
            "We register website domains for companies or organizations "
            "who wish to have websites and expose their brand to the "
            "outside world."
        ),
        "display_order": 4,
        "is_featured": False,
    },
    {
        "icon": "bi-tools",
        "title": "Computer Repair and Maintenance",
        "short_description": "Hardware and software repair, virus cleanup, and day-to-day maintenance.",
        "full_description": (
            "We repair and maintain computers. When your computer has a "
            "hardware or software problem, we provide repair services, "
            "clean the computer of viruses, and install the necessary "
            "software for the smooth running of your computer every day."
        ),
        "display_order": 5,
        "is_featured": False,
    },
    {
        "icon": "bi-box-seam",
        "title": "Hardware, Software Supply and Antivirus Installation",
        "short_description": "Supply of antivirus, office packages, operating systems, and other software your company needs.",
        "full_description": (
            "We supply different software that your company needs at any "
            "time, like antivirus software, office packages, Windows "
            "operating systems, SAGE Line 50, statistical packages, and "
            "many others your company may need."
        ),
        "display_order": 6,
        "is_featured": False,
    },
    {
        "icon": "bi-server",
        "title": "Website and Email Hosting",
        "short_description": "Reliable website and email hosting, configured for secure, worldwide access.",
        "full_description": (
            "We provide website and email hosting services. We configure "
            "our emails so that they can be accessed anywhere around the "
            "world with a high level of security and other features that "
            "make them easier to use."
        ),
        "display_order": 7,
        "is_featured": True,
    },
    {
        "icon": "bi-mortarboard",
        "title": "Training",
        "short_description": "Hands-on training in web design, software development, and design tools.",
        "full_description": (
            "We provide training in different software that you need your "
            "employees to be trained in. Some of the software we provide "
            "training in includes Joomla, WordPress, and Drupal for "
            "website design and development, software development, web "
            "programming, graphics packages such as Adobe Photoshop, and "
            "programming languages such as PHP, CSS, and HTML."
        ),
        "display_order": 8,
        "is_featured": False,
    },
    {
        "icon": "bi-people",
        "title": "Consultancy Services",
        "short_description": "ICT-related consultancy for companies, individuals, organizations, and institutions.",
        "full_description": (
            "We provide ICT-related consultancy services to companies, "
            "individuals, organizations, institutions, and many more."
        ),
        "display_order": 9,
        "is_featured": False,
    },
]


def update_data(apps, schema_editor):
    Service = apps.get_model("services", "Service")
    Service.objects.filter(title__in=OLD_PLACEHOLDER_TITLES).delete()
    for service in REAL_SERVICES:
        Service.objects.create(slug=slugify(service["title"]), **service)


def revert_data(apps, schema_editor):
    Service = apps.get_model("services", "Service")
    Service.objects.filter(title__in=[s["title"] for s in REAL_SERVICES]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("services", "0002_seed_services"),
    ]

    operations = [
        migrations.RunPython(update_data, revert_data),
    ]
