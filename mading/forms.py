from core.forms import PostForm
from .models import Mading


class MadingForm(PostForm):
    class Meta:
        model = Mading
        fields = ["judul", "detail", "kontak", "kategori", "harga"]