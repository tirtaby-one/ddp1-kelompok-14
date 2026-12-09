from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import MadingForm
from .models import Mading


def daftar(request):
    posts = Mading.objects.aktif().order_by("expires_at")
    kategori = request.GET.get("kategori")
    if kategori:
        posts = posts.filter(kategori=kategori)
    return render(request, "mading/daftar.html", {
        "posts": posts,
        "kategori_aktif": kategori,
        "kategori_list": Mading.KATEGORI,
    })


@login_required
def baru(request):
    form = MadingForm(request.POST or None)
    if form.is_valid():
        post = form.save(commit=False)
        post.user = request.user
        post.save()
        return redirect("mading:detail", pk=post.pk)
    return render(request, "mading/baru.html", {"form": form})


def detail(request, pk):
    post = get_object_or_404(Mading.objects.aktif(), pk=pk)
    return render(request, "mading/detail.html", {
        "post": post,
        "bisa_hapus": request.user == post.user,
    })


@login_required
@require_POST
def hapus(request, pk):
    post = get_object_or_404(Mading, pk=pk)
    if post.user != request.user:
        raise PermissionDenied
    post.delete()
    return redirect("mading:daftar")