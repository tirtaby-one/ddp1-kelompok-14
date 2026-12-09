from django.urls import path
from . import views

app_name = "pinjam"

urlpatterns = [
    path("", views.daftar, name="daftar"),
    path("baru/", views.buat, name="buat"),
    path("<int:pk>/", views.detail, name="detail"),
    path("<int:pk>/ambil/", views.ambil, name="ambil"),
    path("<int:pk>/selesai/", views.selesai, name="selesai"),
    path("<int:pk>/hapus/", views.hapus, name="hapus"),
]