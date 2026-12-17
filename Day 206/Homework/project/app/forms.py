from django import forms
from .models import Comment

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        labels = {'text': ''} # აშორებს ზედმეტ სათაურს
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'comment-input',
                'placeholder': 'დაწერეთ კომენტარი...',
                'rows': 3,
            })
        }