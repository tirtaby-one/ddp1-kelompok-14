from django.conf import settings
from django.db import models
from core.models import Post

class JenisPinjam(models.TextChoices):
    TAWARAN = "tawaran", "Tawaran"
    BUTUH = "butuh", "Butuh"


class StatusPinjam(models.TextChoices):
    OPEN = "open", "Tersedia"
    TAKEN = "taken", "Diambil"
    DONE = "done", "Selesai"


class Pinjam(Post):
    jenis = models.CharField(
        max_length=10,
        choices=JenisPinjam.choices
    )

    status = models.CharField(
        max_length=10,
        choices=StatusPinjam.choices,
        default=StatusPinjam.OPEN
    )
    
    taken_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="pinjaman_diambil",
    )