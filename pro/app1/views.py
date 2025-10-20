from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def Home(request):
    return HttpResponse("welcome to new Django App")
def Index(request):
    return HttpResponse("index page")