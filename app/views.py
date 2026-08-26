from django.shortcuts import render

# Create your views here.
def bootstrap(request):
    return render(request,'bootstrap.html')

def alerts(request):
    return render(request,'alerts.html')

def badges(request):
    return render(request,'badges.html')

def breadcrums(request):
    return render(request,'breadcrums.html')

def buttongroup(request):
    return render(request,'buttongroup.html')

def cards(request):
    return render(request,'cards.html')


