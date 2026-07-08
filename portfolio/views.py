from django.shortcuts import get_object_or_404, render

from .models import Project, ProjectCategory


def project_list(request):
    projects = Project.objects.filter(is_active=True).select_related("category")
    category_slug = request.GET.get("category")
    if category_slug:
        projects = projects.filter(category__slug=category_slug)

    context = {
        "projects": projects,
        "categories": ProjectCategory.objects.all(),
        "active_category": category_slug,
    }
    return render(request, "portfolio/list.html", context)


def project_detail(request, slug):
    project = get_object_or_404(
        Project.objects.select_related("category").prefetch_related("technologies", "gallery"),
        slug=slug, is_active=True,
    )
    return render(request, "portfolio/detail.html", {"project": project})
