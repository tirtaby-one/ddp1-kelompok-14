from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.views.decorators.http import require_POST
from .models import Pinjam, StatusPinjam
from .forms import PinjamForm
from django.contrib.auth.decorators import login_required

def daftar(request):
    daftar_pinjam = Pinjam.objects.aktif()

    return render(request, "pinjam/daftar.html", {
        "daftar_pinjam": daftar_pinjam
    })

@login_required
def buat(request):
    if request.method == "POST":
        form = PinjamForm(request.POST)
        if form.is_valid():
            pinjam = form.save(commit=False)
            pinjam.user = request.user
            pinjam.save()
            return redirect("pinjam:daftar")
    else:
        form = PinjamForm()
    return render(request, "pinjam/buat.html", {
        "form": form
    })

def detail(request, pk):
    pinjam = get_object_or_404(Pinjam, pk=pk)

    return render(request, "pinjam/detail.html", {
        "pinjam": pinjam
    })

@login_required
@require_POST
def ambil(request, pk):
    tersedia = Pinjam.objects.aktif().filter(pk=pk, status=StatusPinjam.OPEN)
    tersedia = tersedia.exclude(user_id=request.user.pk)

    berhasil = tersedia.update(
        status=StatusPinjam.TAKEN,
        taken_by=request.user,
    )

    if not berhasil:
        return HttpResponse("Postingan ini tidak bisa diambil.", status=409)

    return redirect("pinjam:detail", pk=pk)

@login_required
@require_POST
def selesai(request, pk):
    pinjam = get_object_or_404(
        Pinjam,
        pk=pk,
        user=request.user,
        status=StatusPinjam.TAKEN
    )

    pinjam.status = StatusPinjam.DONE
    pinjam.save(update_fields=["status"])

    return redirect("pinjam:detail", pk=pk)

@login_required
@require_POST
def hapus(request, pk):
    pinjam = get_object_or_404(
        Pinjam,
        pk=pk,
        user=request.user
    )
    pinjam.delete()
    return redirect("pinjam:daftar")