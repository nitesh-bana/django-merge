from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Post, Profile, Comment



class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('category', 'tags', 'title', 'text', 'thumbnail_image', 'cover_image')



class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ('username', 'email')




class ProfileForm(forms.ModelForm):
    email = forms.EmailField(required=False, label="Email")
    new_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Leave blank to keep current password'}),
        required=False,
        label="New Password"
    )

    class Meta:
        model = Profile
        fields = ('profile_image', 'phone_number', 'state', 'city')


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('name', 'email', 'body')        
