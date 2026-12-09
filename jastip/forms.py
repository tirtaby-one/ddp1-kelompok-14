from core.forms import PostForm
from .models import Jastip


class JastipForm(PostForm):
    class Meta:
        model = Jastip
        fields = ["judul", "detail", "tempat", "lokasi", "upah", "kontak"]
        labels = {
            "judul": "Barang yang dititip",
            "detail": "Catatan (opsional)",
            "tempat": "Beli di",
            "lokasi": "Diantar ke mana?",
            "upah": "Upah (Rp)",
        }