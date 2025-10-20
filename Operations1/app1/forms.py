from django import forms
from django.forms import CharField


class AdditionForm(forms.Form):
    num1=forms.IntegerField()
    num2 = forms.IntegerField()

class BmiForm(forms.Form):
    height=forms.FloatField()
    weight=forms.FloatField()

class Signup(forms.Form):
    gender_choices=(('male','Male'),('female',"Female"))
    role_choices=(('admin','Admin'),('student','Student'))
    username=CharField()
    password=forms.CharField(widget=forms.PasswordInput)
    place=forms.CharField()
    gender=forms.ChoiceField(choices=gender_choices,widget=forms.RadioSelect)
    role=forms.ChoiceField(choices=role_choices)
    email=forms.EmailField()

class SignupForm(forms.Form):
    gender_choices = (('male', 'Male'), ('female', "Female"))

    level_choices=((1.2,'Sedentary(little/no exercise)'),
                   (1.375,'Lightly active(exercise 1-3 days/week)'),
                   (1.55,'Moderately active(exercise 3-5 days/week)'),
                   (1.725,'Very active(exercise 6-7 days/week)'),
                   (1.9,'Extra active(very intense activity)'))
    Weight=forms.IntegerField()
    Height=forms.IntegerField()
    Age=forms.IntegerField()
    Activity_level=forms.ChoiceField(choices=level_choices)
    choose_gender = forms.ChoiceField(choices=gender_choices, widget=forms.RadioSelect)

