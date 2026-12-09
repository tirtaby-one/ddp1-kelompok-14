from datetime import timedelta
from django import forms
from django.utils import timezone


class PostForm(forms.ModelForm):
    DURASI = [(15, "15 menit"), (30, "30 menit"), (60, "1 jam"), (120, "2 jam"), (360, "6 jam"), (720, "12 jam"), (1440, "24 jam"), (2880, "48 jam")]
    durasi = forms.TypedChoiceField(choices=DURASI, coerce=int, label="Tayang selama")

    def save(self, commit=True):
        obj = super().save(commit=False)
        obj.expires_at = timezone.now() + timedelta(minutes=self.cleaned_data["durasi"])
        if commit:
            obj.save()
        return obj