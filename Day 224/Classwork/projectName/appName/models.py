from django import settings
from django.db import models

class Profile(models.Model):
    user = models.Field(settings.AUTH_USER_MODEL, on_delete=models)
    bio = models.TextField(blank=True)

    def str(self):
        return f"{self.user.username} Profile"