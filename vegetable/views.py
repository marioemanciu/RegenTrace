from django.shortcuts import render

# Create your views here.

def vegetable(request): 
    return render(request, 'vegetable/vegetable.html')