from django.conf import settings
from django.db import models


class Profil(models.Model):
    PILIHAN_AVATAR = [(1, 'Avatar 1'), (2, 'Avatar 2'), (3, 'Avatar 3')]

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profil')
    whatsapp = models.CharField(max_length=20, blank=True)
    avatar = models.PositiveSmallIntegerField(choices=PILIHAN_AVATAR, default=1)

    def __str__(self):
        return self.user.username

    @property
    def link_wa(self):
        if not self.whatsapp:
            return ''
        return 'https://wa.me/62' + self.whatsapp[1:]

    @classmethod
    def untuk(cls, user):
        profil, _ = cls.objects.get_or_create(user=user)
        return profil
