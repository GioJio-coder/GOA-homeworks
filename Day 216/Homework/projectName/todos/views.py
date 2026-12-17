import json
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from .models import Task

def _body(request):
    return json.loads(request.body or "{}")

def _serialize(t):
    return {"id": t.id, "title": t.title, "completed": t.completed, "task_owner": t.task_owner.username}

def tasks_view(request):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Unauthorized"}, status=401)

    if request.method == "GET":
        qs = Task.objects.filter(task_owner=request.user)
        return JsonResponse([_serialize(t) for t in qs], safe=False)

    if request.method == "POST":
        title = _body(request).get("title", "").strip()
        if not title:
            return JsonResponse({"error": "Title required"}, status=400)
        t = Task.objects.create(title=title, task_owner=request.user)
        return JsonResponse(_serialize(t), status=201)

    return JsonResponse({"error": "Method not allowed"}, status=405)

def task_detail_view(request, pk):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Unauthorized"}, status=401)

    t = get_object_or_404(Task, pk=pk, task_owner=request.user)

    if request.method == "PATCH":
        data = _body(request)
        if "title" in data and data["title"].strip():
            t.title = data["title"].strip()
        if "completed" in data:
            t.completed = bool(data["completed"])
        t.save()
        return JsonResponse(_serialize(t))

    if request.method == "DELETE":
        t.delete()
        return JsonResponse({"deleted": True})

    return JsonResponse({"error": "Method not allowed"}, status=405)