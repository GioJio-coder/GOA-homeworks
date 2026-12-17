from django.shortcuts import render, get_object_or_404, redirect
from .models import Post
from .forms import CommentForm

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    form = CommentForm(request.POST or None)

    if form.is_valid() and request.user.is_authenticated:
        comment = form.save(commit=False)
        comment.post = post
        comment.author = request.user
        comment.save()
        return redirect('post_detail', pk=post.pk) 

    return render(request, 'post_detail.html', {'post': post, 'form': form})