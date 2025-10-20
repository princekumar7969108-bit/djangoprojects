from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.forms import PasswordInput

from . models import CustomUser



class SignupForm(UserCreationForm):
    role_choices=(('student','Student'),('teacher','Teacher'))
    role=forms.ChoiceField(choices=role_choices)

    gender_choices = (('male', 'Male'), ('female', 'Female'))
    gender = forms.ChoiceField(choices=gender_choices)
    class Meta:
        model=CustomUser
        fields=['username','password1','password2','email','first_name','last_name','phone','gender','role']

class LoginForm(forms.Form):
    username=forms.CharField()
    password=forms.CharField(widget=PasswordInput)
