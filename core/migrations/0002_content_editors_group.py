from django.db import migrations

# app_label -> model names (lowercase) editors can add/change/view.
# Deliberately excludes core.SiteConfiguration (site-wide settings stay
# admin-only) and Django's own auth/permissions models.
EDITABLE_MODELS = {
    "pages": ["homepagecontent", "whychooseusfeature", "companystatistic"],
    "team": ["leader"],
    "services": ["service", "servicegalleryimage"],
    "products": ["product", "productfeature", "productbenefit", "productscreenshot"],
    "portfolio": ["project", "projectcategory", "technology", "projectgalleryimage"],
    "industries": ["industry"],
    "clients": ["client"],
    "partners": ["partner"],
    "testimonials": ["testimonial"],
    "faq": ["faq"],
    "careers": ["jobposting"],
    "resources": ["resource"],
    "blog": ["post", "blogcategory", "blogtag"],
    "contact": ["officelocation"],
}

# Submissions are read-only for editors: they can view/mark-read but not
# create (the public form is the only creator) or delete lead data.
VIEW_CHANGE_ONLY_MODELS = {
    "contact": ["contactsubmission"],
}


def create_group(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")
    ContentType = apps.get_model("contenttypes", "ContentType")

    group, _ = Group.objects.get_or_create(name="Content Editors")
    permissions = []

    for app_label, models in EDITABLE_MODELS.items():
        for model_name in models:
            try:
                ct = ContentType.objects.get(app_label=app_label, model=model_name)
            except ContentType.DoesNotExist:
                continue
            for action in ("view", "add", "change"):
                perm = Permission.objects.filter(content_type=ct, codename=f"{action}_{model_name}").first()
                if perm:
                    permissions.append(perm)

    for app_label, models in VIEW_CHANGE_ONLY_MODELS.items():
        for model_name in models:
            try:
                ct = ContentType.objects.get(app_label=app_label, model=model_name)
            except ContentType.DoesNotExist:
                continue
            for action in ("view", "change"):
                perm = Permission.objects.filter(content_type=ct, codename=f"{action}_{model_name}").first()
                if perm:
                    permissions.append(perm)

    group.permissions.set(permissions)


def remove_group(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Group.objects.filter(name="Content Editors").delete()


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0001_initial"),
        ("auth", "0012_alter_user_first_name_max_length"),
        ("contenttypes", "0002_remove_content_type_name"),
        ("pages", "0005_update_secondary_cta_url"),
        ("team", "0002_seed_leaders"),
        ("services", "0002_seed_services"),
        ("products", "0002_seed_skycollect"),
        ("portfolio", "0002_seed_categories"),
        ("industries", "0002_seed_industries"),
        ("clients", "0001_initial"),
        ("partners", "0001_initial"),
        ("testimonials", "0001_initial"),
        ("faq", "0002_seed_faqs"),
        ("careers", "0001_initial"),
        ("resources", "0001_initial"),
        ("blog", "0002_seed_categories"),
        ("contact", "0002_seed_head_office"),
    ]

    operations = [
        migrations.RunPython(create_group, remove_group),
    ]
