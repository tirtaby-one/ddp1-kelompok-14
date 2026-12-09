from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import JastipForm
from .models import Jastip


def daftar(request):
    
    posts = list(
        Jastip.objects.aktif()
        .select_related("user__profil", "diambil_oleh")
        .order_by("expires_at")
    )
    for p in posts:                     # flag izin dihitung di view, template tinggal baca
        p.milikku = p.user_id == request.user.id
        p.bisa_ambil = (request.user.is_authenticated and p.status == "open" and not p.milikku)
        p.saya_pengambil = p.diambil_oleh_id == request.user.id
    return render(request, "jastip/daftar.html", {"posts": posts})


@login_required
def baru(request):
    form = JastipForm(request.POST or None)
    if form.is_valid():
        post = form.save(commit=False)
        post.user = request.user
        post.save()
        return redirect("jastip:daftar")
    return render(request, "jastip/baru.html", {"form": form})


@login_required
@require_POST
def ambil(request, pk):
    # Satu UPDATE atomik: hanya berhasil kalau masih open, belum kedaluwarsa,
    # dan bukan postingan sendiri. Dua orang menekan bersamaan, hanya satu yang dapat.
    Jastip.objects.aktif().filter(pk=pk, status="open").exclude(user=request.user).update(
        status="diambil", diambil_oleh=request.user
    )
    return redirect("jastip:daftar")


@login_required
@require_POST
def hapus(request, pk):
    post = get_object_or_404(Jastip, pk=pk)
    if post.user != request.user:
        raise PermissionDenied
    post.delete()
    return redirect("jastip:daftar")