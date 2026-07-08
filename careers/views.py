from django.shortcuts import get_object_or_404, render
from django.utils.html import strip_tags

from core.models import SiteConfiguration
from core.utils import safe_json_ld

from .models import JobPosting


def job_list(request):
    jobs = JobPosting.objects.filter(is_active=True)
    return render(request, "careers/list.html", {"jobs": jobs})


EMPLOYMENT_TYPE_SCHEMA_MAP = {
    JobPosting.EMPLOYMENT_FULL_TIME: "FULL_TIME",
    JobPosting.EMPLOYMENT_PART_TIME: "PART_TIME",
    JobPosting.EMPLOYMENT_CONTRACT: "CONTRACTOR",
    JobPosting.EMPLOYMENT_INTERNSHIP: "INTERN",
}


def job_detail(request, slug):
    job = get_object_or_404(JobPosting, slug=slug, is_active=True)
    site_config = SiteConfiguration.get_solo()

    job_schema = {
        "@context": "https://schema.org",
        "@type": "JobPosting",
        "title": job.title,
        "description": strip_tags(job.description),
        "datePosted": job.posted_date.isoformat(),
        "employmentType": EMPLOYMENT_TYPE_SCHEMA_MAP.get(job.employment_type, "FULL_TIME"),
        "hiringOrganization": {
            "@type": "Organization",
            "name": site_config.company_name,
            "sameAs": request.build_absolute_uri("/"),
        },
        "jobLocation": {
            "@type": "Place",
            "address": {
                "@type": "PostalAddress",
                "addressLocality": job.location,
                "addressCountry": "NG",
            },
        },
    }
    if job.closing_date:
        job_schema["validThrough"] = job.closing_date.isoformat()

    context = {
        "job": job,
        "job_schema_json": safe_json_ld(job_schema),
    }
    return render(request, "careers/detail.html", context)
