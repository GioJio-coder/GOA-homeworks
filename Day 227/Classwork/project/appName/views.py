from django.shortcuts import render
from .forms import AvatarForm

def edit_avatar(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = AvatarForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return ('profile')
    else:
        form = AvatarForm(instance=profile)
    return render(request.html_or_template_name, {'form': form, 'profile': profile})