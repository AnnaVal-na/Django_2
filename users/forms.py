from django import forms
from django.contrib.auth.forms import UserCreationForm, PasswordResetForm
from .models import User


class UserRegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['email', 'password1', 'password2', 'phone', 'country', 'avatar']


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['phone', 'country', 'avatar']


class CustomPasswordResetForm(PasswordResetForm):
    email = forms.EmailField(label="Email", max_length=254)
