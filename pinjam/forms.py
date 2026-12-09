from core.forms import PostForm
from .models import Pinjam


class PinjamForm(PostForm):
    class Meta:
        model = Pinjam
        fields = ["judul", "detail", "kontak", "jenis", "durasi"]