from django import forms
from django.contrib.auth.models import User
from .models import UserProfile

class UserForm(forms.ModelForm):
    profile_image = forms.ImageField(required=False)

    class Meta:
        model = User
        fields = ["first_name", "username", "password", "email"]
        widgets = {
            'first_name': forms.TextInput(attrs={'placeholder': 'Enter your name'}),
            'username': forms.TextInput(attrs={'placeholder': 'Choose a username'}),
            'password': forms.PasswordInput(attrs={'placeholder': 'Create a password'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Enter your email address'}),
        }

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['profile_image']
