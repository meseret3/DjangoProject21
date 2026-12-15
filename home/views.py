from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    context = {
        'name':'Meseret',
        'role':'IT Tech',
        'department':'IT'
    }
    return render(request,'home/index.html',context)

# Create your views here.
