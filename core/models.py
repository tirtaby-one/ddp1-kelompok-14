import re
from django.conf import settings
from django.db import models
from django.utils import timezone

class PostQuerySet(models.QuerySet):
    def aktif(self):
        """Hanya postingan yang belum kedaluwarsa."""
        return self.filter(expires_at__gt=timezone.now())

class Post(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    judul = models.CharField(max_length=100)
    detail = models.TextField(blank=True)
    kontak = models.CharField(max_length=20, help_text="Nomor WhatsApp, contoh 081234567890")
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()

    objects = PostQuerySet.as_manager()

    class Meta:
        abstract = True
        ordering = ["-created_at"]

    def __str__(self):
        return self.judul

    @property
    def is_expired(self):
        return timezone.now() >= self.expires_at

    @property
    def sisa_detik(self):
        return max(0, int((self.expires_at - timezone.now()).total_seconds()))

    @property
    def wa_link(self):
        nomor = re.sub(r"\D", "", self.kontak)   # buang spasi, +, dan tanda hubung
        if nomor.startswith("0"):
            nomor = "62" + nomor[1:]              # 0812... jadi 62812...
        return f"https://wa.me/{nomor}"