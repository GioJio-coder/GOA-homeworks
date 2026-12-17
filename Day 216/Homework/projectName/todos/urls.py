from django.urls import path
from . import views, auth_views

urlpatterns = [
    path("auth/me/", auth_views.me_view),
    path("auth/register/", auth_views.register_view),
    path("auth/login/", auth_views.login_view),
    path("auth/logout/", auth_views.logout_view),
    path("tasks/", views.tasks_view),
    path("tasks/<int:pk>/", views.task_detail_view),
]