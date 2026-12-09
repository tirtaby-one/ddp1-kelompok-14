
from django.contrib import admin
from django.urls import include, path
from django.shortcuts import redirect

urlpatterns = [
    path('', lambda request: redirect('mading/')),
    path('admin/', admin.site.urls),
    path('mading/', include('mading.urls')),
    path('pinjam/', include('pinjam.urls')),
    path('jastip/', include('jastip.urls')),
    path('', include('akun.urls')),
]
