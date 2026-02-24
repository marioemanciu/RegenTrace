from django.shortcuts import render

# Create your views here.

def dairy(request): 
    return render(request, 'dairy/dairy.html')