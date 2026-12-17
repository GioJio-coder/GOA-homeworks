from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Task


@login_required
def home_view(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        if title:
            Task.objects.create(task_owner=request.user, title=title)
        return redirect("home")

    tasks = Task.objects.filter(task_owner=request.user)
    return render(request, "home.html", {"tasks": tasks})


@login_required
def toggle_task(request, pk):
    task = get_object_or_404(Task, pk=pk, task_owner=request.user)
    task.completed = not task.completed
    task.save()
    return redirect("home")


@login_required
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk, task_owner=request.user)
    if request.method == "POST":
        task.delete()
    return redirect("home")