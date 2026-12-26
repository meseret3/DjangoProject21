from django.shortcuts import render
from django.http import HttpResponse
from .models import Asset

# def home(request):
#     context = {
#         'name':'Meseret',
#         'role':'IT Tech',
#         'department':'IT'
#     }
#     return render(request,'home/index.html',context)

# def home(request):
#     services =[
#         'Network Support',
#         'Printer Support',
#         'Software Installation',
#         'Computer Maintenance'

#     ]
#     context = {
#         'services':services
#     }

#     return render(request,'home/index.html',context)
# Create your views here.
def home(request):
    assets = Asset.objects.all()
    countA = Asset.objects.count()
    context ={
        'assets':assets,
        'CA':countA,
    }
    return render(request,'home/index.html',context)

