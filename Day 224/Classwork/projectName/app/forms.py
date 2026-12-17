from django import forms
from django.contrib.auth.models import User


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "email"]

    def clean_username(self):
        u = self.cleaned_data["username"].strip()
        if User.objects.exclude(pk=self.instance.pk).filter(username=u).exists():
            raise forms.ValidationError("ეს სახელი უკვე დაკავებულია.")
        return u