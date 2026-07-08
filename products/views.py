from django.shortcuts import get_object_or_404, render

from core.models import SiteConfiguration
from core.utils import safe_json_ld

from .models import Product


def product_list(request):
    products = Product.objects.filter(is_active=True)
    return render(request, "products/list.html", {"products": products})


def product_detail(request, slug):
    product = get_object_or_404(
        Product.objects.prefetch_related("features", "benefits", "screenshots"),
        slug=slug, is_active=True,
    )
    site_config = SiteConfiguration.get_solo()

    product_schema = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": product.name,
        "description": product.short_description,
        "brand": {"@type": "Organization", "name": site_config.company_name},
    }
    if product.logo:
        product_schema["image"] = request.build_absolute_uri(product.logo.url)

    context = {
        "product": product,
        "product_schema_json": safe_json_ld(product_schema),
    }
    return render(request, "products/detail.html", context)
