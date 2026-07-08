from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from blog.models import Post
from careers.models import JobPosting
from portfolio.models import Project
from products.models import Product
from services.models import Service


class StaticViewSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.7

    def items(self):
        return [
            "home",
            "contact:contact",
            "faq:faq_list",
            "services:service_list",
            "products:product_list",
            "portfolio:project_list",
            "careers:job_list",
            "resources:resource_list",
            "blog:post_list",
        ]

    def location(self, item):
        return reverse(item)


class ServiceSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.8

    def items(self):
        return Service.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.updated_at


class ProductSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.8

    def items(self):
        return Product.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.updated_at


class ProjectSitemap(Sitemap):
    changefreq = "yearly"
    priority = 0.6

    def items(self):
        return Project.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.updated_at


class PostSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.6

    def items(self):
        return Post.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.updated_at


class JobPostingSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.5

    def items(self):
        return JobPosting.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.updated_at


sitemaps = {
    "static": StaticViewSitemap,
    "services": ServiceSitemap,
    "products": ProductSitemap,
    "portfolio": ProjectSitemap,
    "blog": PostSitemap,
    "careers": JobPostingSitemap,
}
