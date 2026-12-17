from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.shortcuts import render, redirect, get_object_or_404
from django.utils.http import url_has_allowed_host_and_scheme
from .models import Task


def _safe_next(request, fallback="home"):
    nxt = request.GET.get("next") or request.POST.get("next")
    if nxt and url_has_allowed_host_and_scheme(nxt, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
        return nxt
    return fallback


def register_view(request):
    if request.user.is_authenticated:
        return redirect("home")
    form = UserCreationForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            login(request, form.save())
            messages.success(request, "ანგარიში წარმატებით შეიქმნა.")
            return redirect("home")
        messages.error(request, "შეამოწმეთ რეგისტრაციის ველები.")
    return render(request, "auth.html", {"form": form, "mode": "register"})


def login_view(request):
    nxt = _safe_next(request)
    if request.user.is_authenticated:
        return redirect(nxt)
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            login(request, form.get_user())
            return redirect(nxt)
        messages.error(request, "არასწორი მომხმარებელი ან პაროლი.")
    return render(request, "auth.html", {"form": form, "mode": "login", "next": nxt})


def logout_view(request):
    if request.method == "POST":
        logout(request)
        messages.info(request, "გახვედით სისტემიდან.")
        return redirect("login")
    return redirect("home")


@login_required
def home_view(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        if not title:
            messages.error(request, "დავალების ტექსტი ცარიელია.")
        else:
            Task.objects.create(task_owner=request.user, title=title)
            messages.success(request, "დავალება დაემატა.")
        return redirect("home")

    tasks = Task.objects.filter(task_owner=request.user)
    return render(request, "home.html", {"tasks": tasks})


@login_required
def toggle_task(request, pk):
    if request.method != "POST":
        return redirect("home")
    task = get_object_or_404(Task, pk=pk, task_owner=request.user)
    task.completed = not task.completed
    task.save()
    return redirect("home")


@login_required
def delete_task(request, pk):
    if request.method != "POST":
        return redirect("home")
    task = get_object_or_404(Task, pk=pk, task_owner=request.user)
    task.delete()
    messages.info(request, "დავალება წაიშალა.")
    return redirect("home")