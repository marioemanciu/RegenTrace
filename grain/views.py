from django.shortcuts import render
from .models import GrainFarm

# Create your views here.

def grain(request):
    farms = GrainFarm.objects.all() 
    return render(request, 'grain/grain.html', {"farms": farms})