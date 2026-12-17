from django.contrib import messages as msg
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required as auth_req
from django.contrib.auth.forms import UserCreationForm as RegF, AuthenticationForm as LogF
from django.shortcuts import render, redirect, get_object_or_404 as go404
from django.utils.http import url_has_allowed_host_and_scheme as safe
from .forms import ProfileForm as ProfF
from .models import Task


def _nxt(r):
    u = r.GET.get("next") or r.POST.get("next")
    return u if u and safe(u, {r.get_host()}, r.is_secure()) else "home"


def register_view(r):
    if r.user.is_authenticated:
        return redirect("home")
    f = RegF(r.POST or None)
    if r.method == "POST":
        if f.is_valid():
            login(r, f.save())
            return redirect("home")
        msg.error(r, "შეცდომა.")
    return render(r, "auth.html", {"form": f, "mode": "register"})


def login_view(r):
    nxt = _nxt(r)
    if r.user.is_authenticated:
        return redirect(nxt)
    f = LogF(r, data=r.POST or None)
    if r.method == "POST":
        if f.is_valid():
            login(r, f.get_user())
            return redirect(nxt)
        msg.error(r, "არასწორია.")
    return render(r, "auth.html", {"form": f, "mode": "login", "next": nxt})


def logout_view(r):
    if r.method == "POST":
        logout(r)
        return redirect("login")
    return redirect("home")


@auth_req
def profile_view(r):
    f = ProfF(r.POST or None, instance=r.user)
    if r.method == "POST":
        if f.is_valid():
            f.save()
            msg.success(r, "განახლდა.")
            return redirect("profile")
        msg.error(r, "შეცდომა.")
    return render(r, "profile.html", {"form": f})


@auth_req
def home_view(r):
    if r.method == "POST":
        t = r.POST.get("title", "").strip()
        Task.objects.create(task_owner=r.user, title=t) if t else msg.error(r, "ცარიელია.")
        return redirect("home")
    return render(r, "home.html", {"tasks": Task.objects.filter(task_owner=r.user)})


@auth_req
def toggle_task(r, pk):
    if r.method == "POST":
        t = go404(Task, pk=pk, task_owner=r.user)
        t.completed = not t.completed
        t.save()
    return redirect("home")


@auth_req
def delete_task(r, pk):
    if r.method == "POST":
        go404(Task, pk=pk, task_owner=r.user).delete()
    return redirect("home")