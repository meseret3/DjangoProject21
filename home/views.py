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
        form = AssetForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=AssetForm
    return render(request,'home/add_asset.html',{'form':form})

def edit_asset(request, id):

    asset = Asset.objects.get(id=id)

    if request.method == 'POST':
        form = AssetForm(request.POST, instance=asset)

        if form.is_valid():
            form.save()
            return redirect('home')

    else:
        form = AssetForm(instance=asset)

    return render(
        request,
        'home/edit_asset.html',
        {'form': form, 'asset': asset}
    )

def delete_asset(request, id):

    asset = Asset.objects.get(id=id)

    if request.method == 'POST':
        asset.delete()
        return redirect('home')

    return render(
        request,
        'home/delete_asset.html',
        {'asset': asset}
    )
