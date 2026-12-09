from django.db import models
from core.models import Post

# Create your models here.
class Mading(Post):
    KATEGORI = [
        ("sale", "Sisa dagangan"),
        ("jasa", "Jasa"),
        ("hilang", "Hilang & ketemu"),
    ]
    kategori = models.CharField(max_length=10, choices=KATEGORI)
    harga = models.PositiveIntegerField(null=True, blank=True)

    @property
    def harga_rupiah(self):
        if self.harga is None:
            return ""
        return "Rp"+f"{self.harga:,}".replace(",", ".")
