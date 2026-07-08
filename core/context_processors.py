from .models import SiteConfiguration
from .utils import safe_json_ld


def site_settings(request):
    """Makes SiteConfiguration + Organization JSON-LD available in every template."""
    config = SiteConfiguration.get_solo()

    same_as = [
        url for url in [
            config.facebook_url, config.twitter_url, config.linkedin_url,
            config.instagram_url, config.youtube_url,
        ] if url
    ]
    organization_schema = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": config.company_name,
        "url": request.build_absolute_uri("/"),
    }
    if config.short_description:
        organization_schema["description"] = config.short_description
    if config.email:
        organization_schema["email"] = config.email
    if config.phone:
        organization_schema["telephone"] = config.phone
    if config.address:
        organization_schema["address"] = config.address
    if config.logo:
        organization_schema["logo"] = request.build_absolute_uri(config.logo.url)
    if same_as:
        organization_schema["sameAs"] = same_as

    return {
        "site_config": config,
        "organization_schema_json": safe_json_ld(organization_schema),
    }
