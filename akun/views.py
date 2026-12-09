from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/saya/')
    else:
        form = UserCreationForm()
    return render(request, 'akun/register.html', {'form': form})


@login_required
def saya(request):
    return render(request, 'akun/saya.html')