from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)