from django.db import models


class JenisPinjam(models.TextChoices):
    TAWARAN = "tawaran", "Tawaran"
    BUTUH = "butuh", "Butuh"


class StatusPinjam(models.TextChoices):
    OPEN = "open", "Tersedia"
    TAKEN = "taken", "Diambil"
    DONE = "done", "Selesai"