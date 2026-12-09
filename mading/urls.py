from django.urls import path
from . import views

app_name = "mading"
urlpatterns = [
    path("", views.daftar, name="daftar"),
    path("baru/", views.baru, name="baru"),
    path("<int:pk>/", views.detail, name="detail"),
    path("<int:pk>/hapus/", views.hapus, name="hapus"),
]