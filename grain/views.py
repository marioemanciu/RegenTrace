from django.shortcuts import render

# Create your views here.

def grain(request): 
    return render(request, 'grain/grain.html')