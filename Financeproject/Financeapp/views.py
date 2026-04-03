from django.shortcuts import render

# Create your views here.


def homepage(request):
    return render(request,'homepage.html')

def landingpage(request):
    return render(request,'landingpage.html')

def logout(request):
    return render(request,'homepage.html')