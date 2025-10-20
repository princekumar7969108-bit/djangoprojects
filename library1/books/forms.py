from django import forms
from django.contrib.admindocs.views import user_has_model_view_permission
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.forms import CharField
# class AddBooks(forms.Form):
#     Title=forms.CharField()
#     Author=forms.CharField()
#     pages=forms.IntegerField()
#     Price=forms.IntegerField()
#     language=forms.CharField()

from .models import Book
class AddBooks(forms.ModelForm):
    class Meta:
        model=Book
        fields="__all__"




