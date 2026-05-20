from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_http_methods

from .forms import ResourceForm
from .models import Resource


def resource_list(request):
    resources = Resource.objects.all()
    return render(request, "catalog/list.html", {"resources": resources})


@require_http_methods(["GET", "POST"])
def resource_create(request):
    form = ResourceForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect(reverse("resource_list"))
    return render(request, "catalog/form.html", {"form": form, "title": "Créer"})


@require_http_methods(["GET", "POST"])
def resource_update(request, pk: int):
    resource = get_object_or_404(Resource, pk=pk)
    form = ResourceForm(request.POST or None, instance=resource)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect(reverse("resource_list"))
    return render(
        request,
        "catalog/form.html",
        {"form": form, "title": "Modifier", "resource": resource},
    )


@require_http_methods(["GET", "POST"])
def resource_delete(request, pk: int):
    resource = get_object_or_404(Resource, pk=pk)
    if request.method == "POST":
        resource.delete()
        return redirect(reverse("resource_list"))
    return render(request, "catalog/delete.html", {"resource": resource})
