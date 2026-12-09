from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('mading/', include('mading.urls')),
    path('pinjam/', include('pinjam.urls')),
    path('', include('akun.urls')),
]