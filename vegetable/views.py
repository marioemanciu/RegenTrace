from django.shortcuts import render
from .models import VegetableProduct
from datetime import date, timedelta

def vegetable(request):
    vegetables = VegetableProduct.objects.all().order_by('-harvest_date')
    
    week_ago = date.today() - timedelta(days=7)
    recent_count = vegetables.filter(harvest_date__gte=week_ago).count()
    
    context = {
        'vegetables': vegetables,
        'total_vegetables': vegetables.count(),
        'recent_harvests': recent_count,
        'home_url': '/',  # Add this for home button
    }
    return render(request, 'vegetable/vegetable.html', context)