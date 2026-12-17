import json
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.http import JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie

def _body(request):
    return json.loads(request.body or "{}")

@ensure_csrf_cookie
def me_view(request):
    if not request.user.is_authenticated:
        return JsonResponse({"authenticated": False}, status=401)
    return JsonResponse({"authenticated": True, "username": request.user.username})

@ensure_csrf_cookie
def register_view(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST required"}, status=405)
    form = UserCreationForm(_body(request))
    if form.is_valid():
        user = form.save()
        login(request, user)
        return JsonResponse({"username": user.username}, status=201)
    return JsonResponse({"errors": form.errors}, status=400)

@ensure_csrf_cookie
def login_view(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST required"}, status=405)
    form = AuthenticationForm(request, data=_body(request))
    if form.is_valid():
        user = form.get_user()
        login(request, user)
        return JsonResponse({"username": user.username})
    return JsonResponse({"errors": form.errors}, status=400)

def logout_view(request):
    if request.method == "POST":
        logout(request)
    return JsonResponse({"ok": True})