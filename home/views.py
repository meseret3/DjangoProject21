from django.shortcuts import redirect, render
from django.http import HttpResponse
from .models import Asset
from .forms import AssetForm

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

def add_asset(request):
    if request.method=='POST':
        form = AssetForm(request.post)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=AssetForm
    return render(request,'home/add_asset.html',{'form':form})
