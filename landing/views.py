from django.shortcuts import render

def home(request):
    """Home landing page with hero and soil teaser."""
    return render(request, 'landing/home.html')
