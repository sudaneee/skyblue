from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from core.models import SiteConfiguration
from core.utils import safe_json_ld

from .models import BlogCategory, Post


def post_list(request):
    posts = Post.objects.filter(is_active=True).select_related("category")
    category_slug = request.GET.get("category")
    if category_slug:
        posts = posts.filter(category__slug=category_slug)

    paginator = Paginator(posts, 9)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "page_obj": page_obj,
        "categories": BlogCategory.objects.all(),
        "active_category": category_slug,
    }
    return render(request, "blog/list.html", context)


def post_detail(request, slug):
    post = get_object_or_404(
        Post.objects.select_related("category").prefetch_related("tags"),
        slug=slug, is_active=True,
    )
    site_config = SiteConfiguration.get_solo()

    article_schema = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": post.title,
        "description": post.excerpt,
        "datePublished": post.published_at.isoformat(),
        "dateModified": post.updated_at.isoformat(),
        "author": {"@type": "Organization", "name": post.author_name},
        "publisher": {"@type": "Organization", "name": site_config.company_name},
    }
    if post.featured_image:
        article_schema["image"] = [request.build_absolute_uri(post.featured_image.url)]

    context = {
        "post": post,
        "article_schema_json": safe_json_ld(article_schema),
    }
    return render(request, "blog/detail.html", context)
