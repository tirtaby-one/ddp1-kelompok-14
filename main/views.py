from django.shortcuts import render

# Create your views here.
def halo(request):
    return render(request, 'main/test.html', {'name' : 'Tirta'})
