from django.shortcuts import render
from core.models import Product
from django.db.models import Avg

def dairy(request):
    """Dairy traceability page stub - matches nav expectation."""
    dairy_products = Product.objects.filter(category='dairy')
    avg_carbon = dairy_products.aggregate(avg=Avg('carbon_per_kg'))['avg'] or 0
    
    context = {
        'dairy_products': dairy_products,
        'avg_carbon': avg_carbon,
    }
    return render(request, 'dairy/dairy.html', context)
