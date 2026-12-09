from django.conf import settings
from django.db import models
from core.models import Post


class Jastip(Post):
    STATUS = [("open", "Open"), ("diambil", "Diambil")]

    tempat = models.CharField(max_length=50, help_text="Beli di mana? Contoh: Kantin MaGenta")
    lokasi = models.CharField(max_length=100, help_text="Diantar ke mana? Contoh: A5.02")
    upah = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=10, choices=STATUS, default="open")
    diambil_oleh = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True,
        on_delete=models.SET_NULL, related_name="jastip_diambil",
    )

    @property
    def upah_rupiah(self):
        return "Rp" + f"{self.upah:,}".replace(",", ".")
