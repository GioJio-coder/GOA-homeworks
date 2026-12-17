import random
from django.conf import settings
from django.contrib.auth import login, get_user_model
from django.core.mail import send_mail
from rest_framework.decorators import action, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

User = get_user_model()

@action(detail=False, methods=["post"], url_path="forgot-password")
@permission_classes([AllowAny])
def forgot_password(self, r):
    u = User.objects.filter(email__iexact=(r.data.get("email") or "").strip()).first()
    if not u:
        return Response({"message": "invalid email"})
    c = str(random.randint(100000, 999999))
    send_mail("Verification Code", f"Your verification code is {c}", settings.EMAIL_HOST_USER, [u.email])
    r.session["reset_code"], r.session["reset_uid"] = c, u.pk
    return Response({"message": "Verification code sent, check your email"})

@action(detail=False, methods=["post"], url_path="reset-password")
@permission_classes([AllowAny])
def reset_password(self, r):
    d, uid, c = r.data, r.session.get("reset_uid"), r.session.get("reset_code")
    if not (uid and c and str(d.get("user_verification_code", "")).strip() == c and d.get("new_password")):
        return Response({"message": "Invalid Verification Code"})
    u = User.objects.filter(pk=uid).first()
    if not u:
        return Response({"message": "invalid request"})
    u.set_password(d["new_password"])
    u.save()
    r.session.pop("reset_code", None)
    r.session.pop("reset_uid", None)
    login(r, u)
    return Response({"message": "password updated succesfully"})