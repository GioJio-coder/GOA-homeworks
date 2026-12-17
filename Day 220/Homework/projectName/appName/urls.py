from django.urls import path
from . import views

urlpatterns = [
    path("", views.home_view, name="home"),
    path("toggle/<int:pk>/", views.toggle_task, name="toggle_task"),
    path("delete/<int:pk>/", views.delete_task, name="delete_task"),
]