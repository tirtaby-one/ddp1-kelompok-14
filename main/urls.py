from django.urls import path
from . import views

urlpatterns = [
    path('halo/', views.halo, name='Halo'),
]