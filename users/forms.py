from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django import  forms

User = get_user_model()

class RegisterForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email", "phone")
        labels = {"username": "Логин", "email": "Эл. почта", "phone": "Телефон"}