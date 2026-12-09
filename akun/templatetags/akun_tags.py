from django import template
from django.templatetags.static import static

register = template.Library()


@register.filter
def avatar_url(user):
    profil = getattr(user, "profil", None)
    gender = getattr(profil, "gender", "")
    if gender not in ("cowo", "cewe"):
        gender = "default"
    return static(f"akun/avatar/{gender}.png")


@register.filter
def nama_tampil(user):
    return user.get_full_name() or user.get_username()