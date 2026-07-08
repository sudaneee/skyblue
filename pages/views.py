from django.shortcuts import render

from blog.models import Post
from clients.models import Client
from industries.models import Industry
from partners.models import Partner
from portfolio.models import Project
from products.models import Product
from services.models import Service
from team.models import Leader
from testimonials.models import Testimonial

from .models import CompanyStatistic, HomePageContent, WhyChooseUsFeature


def home(request):
    home_content = HomePageContent.get_solo()
    context = {
        "home": home_content,
        "why_choose_us_features": WhyChooseUsFeature.objects.filter(is_active=True),
        "company_statistics": CompanyStatistic.objects.filter(is_active=True),
        "leaders": Leader.objects.filter(is_active=True) if home_content.show_leadership else Leader.objects.none(),
        "services": Service.objects.filter(is_active=True)[:6] if home_content.show_services else Service.objects.none(),
        "featured_products": Product.objects.filter(is_active=True, is_featured=True).prefetch_related("features") if home_content.show_products else Product.objects.none(),
        "featured_projects": Project.objects.filter(is_active=True, is_featured=True).select_related("category")[:3] if home_content.show_portfolio else Project.objects.none(),
        "industries": Industry.objects.filter(is_active=True) if home_content.show_industries else Industry.objects.none(),
        "testimonials": Testimonial.objects.filter(is_active=True, is_featured=True) if home_content.show_testimonials else Testimonial.objects.none(),
        "clients": Client.objects.filter(is_active=True) if home_content.show_clients else Client.objects.none(),
        "partners": Partner.objects.filter(is_active=True) if home_content.show_clients else Partner.objects.none(),
        "latest_posts": Post.objects.filter(is_active=True).select_related("category")[:3] if home_content.show_blog else Post.objects.none(),
    }
    return render(request, "pages/home.html", context)
