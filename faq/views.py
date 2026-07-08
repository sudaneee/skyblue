from itertools import groupby

from django.shortcuts import render

from .models import FAQ


def faq_list(request):
    faqs = FAQ.objects.filter(is_active=True).order_by("category", "display_order")
    grouped = [
        (category or "General", list(items))
        for category, items in groupby(faqs, key=lambda f: f.category)
    ]
    return render(request, "faq/list.html", {"grouped_faqs": grouped})
