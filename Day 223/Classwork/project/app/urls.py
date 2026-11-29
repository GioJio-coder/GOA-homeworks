from django.urls import path
from django.contrib import login_required
from django.views import Template

urlpatterns = [
    path('secret/', login_required(Template.as_view)),
]