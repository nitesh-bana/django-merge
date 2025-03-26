from django import forms

from .models import Post,User


class PostForm(forms.ModelForm):

    class Meta:
        model = Post
        fields = ('title', 'text')

class SignupForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ('username','email','password','phone_no','state','country','city','profile_image')

