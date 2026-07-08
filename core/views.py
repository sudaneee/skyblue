from django.conf import settings
from django.http import HttpResponse
from django.urls import reverse


def robots_txt(request):
    sitemap_url = request.build_absolute_uri(reverse("django.contrib.sitemaps.views.sitemap"))

    if settings.DEBUG:
        # Block crawling entirely until this site is live — an unfinished
        # dev/staging build should never end up indexed by accident.
        lines = ["User-agent: *", "Disallow: /"]
    else:
        lines = [
            "User-agent: *",
            "Disallow: /admin/",
            "Disallow: /ckeditor5/",
            "Allow: /",
            f"Sitemap: {sitemap_url}",
        ]

    return HttpResponse("\n".join(lines), content_type="text/plain")
