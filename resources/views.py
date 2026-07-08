from django.shortcuts import render

from .models import Resource


def resource_list(request):
    resources = Resource.objects.filter(is_active=True)
    return render(request, "resources/list.html", {"resources": resources})
