from django.conf import settings
from django.db import models


class Profil(models.Model):
    GENDER = [("cowo", "Cowo"), ("cewe", "Cewe")]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profil"
    )
    gender = models.CharField(max_length=4, choices=GENDER, blank=True)

    def __str__(self):
        return f"Profil {self.user.get_username()}"