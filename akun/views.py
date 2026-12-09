import re

from django.contrib.auth import get_user_model, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render

from .models import Profil

POLA_WA = re.compile(r'^08(1[1-9]|2[1-3]|3[1-3]|38|5[1-3]|5[5-9]|77|78|8[1-9]|9[5-9])\d{6,9}$')


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profil.untuk(user)
            login(request, user)
            return redirect('/saya/')
    else:
        form = UserCreationForm()
    return render(request, 'akun/register.html', {'form': form})


@login_required
def saya(request):
    profil = Profil.untuk(request.user)
    error = None
    editing = bool(request.GET.get('edit'))
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        whatsapp = ''.join(c for c in request.POST.get('whatsapp', '') if c.isdigit())
        avatar = request.POST.get('avatar', '')
        User = get_user_model()
        if not username:
            error = 'Username tidak boleh kosong.'
        elif User.objects.filter(username=username).exclude(pk=request.user.pk).exists():
            error = 'Username sudah dipakai.'
        elif whatsapp and not POLA_WA.match(whatsapp):
            error = 'Nomor WhatsApp tidak valid. Pakai nomor HP Indonesia berawalan 08 (10 sampai 13 digit), contoh 081234567890.'
        elif avatar not in ('1', '2', '3'):
            error = 'Pilih salah satu avatar.'
        else:
            request.user.username = username
            request.user.save()
            profil.whatsapp = whatsapp
            profil.avatar = int(avatar)
            profil.save()
            return redirect('/saya/?tersimpan=1')
        editing = True
    return render(request, 'akun/saya.html', {
        'profil': profil,
        'error': error,
        'editing': editing,
        'tersimpan': request.GET.get('tersimpan'),
    })