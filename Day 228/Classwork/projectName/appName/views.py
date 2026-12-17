import random
from django.conf import settings
from django.contrib.auth import login
from django.core.mail import send_mail
from rest_framework.decorators import action
from rest_framework.response import Response

@action(detail=False, methods=['post'], url_path='forgot-password')
def forgot_password(self, request):
    email = request.data.get('email')
    if email != request.user.email:
        return Response({'message': 'invalid email'})
    code = random.randint(100000, 999999)
    send_mail('Verification Code', f'Your verification code is {code}', settings.EMAIL_HOST_USER, [email])
    request.session['verification_code'] = code
    return Response({'message': 'Verification code sent, check your email'})

@action(detail=False, methods=['post'], url_path='reset-password')
def reset_password(self, request):
    d = request.data
    if not d.get('user_verification_code') or str(d.get('user_verification_code')) != str(request.session.get('verification_code')):
        return Response({'message': 'Invalid Verification Code'})
    request.user.set_password(d.get('new_password'))
    request.user.save()
    request.session.pop('verification_code', None)
    login(request, request.user)
    return Response({'message': 'password updated succesfully'})