from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse('welcome to my first Django App')

# Create your views here.
