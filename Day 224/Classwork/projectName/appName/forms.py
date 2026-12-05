from django import forms
from django.contrib import user_model
from .models import Profile

User = user_model()

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["name", "lastname", "email"]


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["bio"]