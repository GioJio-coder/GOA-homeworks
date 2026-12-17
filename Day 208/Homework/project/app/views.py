from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.core import signing
from django.core.mail import send_mail
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse

def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        user = form.save(commit=False)
        user.email = request.POST.get('email', '')
        user.is_active = False
        user.save()

        token = signing.dumps(user.pk)
        link = request.build_absolute_uri(reverse('verify_email', args=[token]))
        send_mail(
            'მეილის დადასტურება',
            f'დააჭირეთ ბმულს გასააქტიურებლად: {link}',
            None,
            [user.email],
        )
        return render(request, 'check_email.html')
    return render(request, 'register.html', {'form': form})

def verify_email(request, token):
    try:
        pk = signing.loads(token, max_age=86400)  # 24 საათი
    except signing.BadSignature:
        return render(request, 'verify_failed.html')

    user = get_object_or_404(User, pk=pk)
    user.is_active = True
    user.save()
    return redirect('login')