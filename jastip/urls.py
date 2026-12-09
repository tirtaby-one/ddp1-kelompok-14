from django.urls import path
from . import views

app_name = "jastip"
urlpatterns = [
    path("", views.daftar, name="daftar"),
    path("baru/", views.baru, name="baru"),
    path("<int:pk>/ambil/", views.ambil, name="ambil"),
    path("<int:pk>/hapus/", views.hapus, name="hapus"),
]