from django.shortcuts import render

# Create your views here.
def beef(request): 
    return render(request, 'beef/beef.html')