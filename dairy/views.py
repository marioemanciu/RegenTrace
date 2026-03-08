from django.shortcuts import render
from core.models import Product
from django.db.models import Avg

def dairy(request):
    dairy_products = Product.objects.filter(type__iexact='dairy')
    avg_carbon = dairy_products.aggregate(avg=Avg('carbon_kg'))['avg'] or 0

    context = {
        'dairy_products': dairy_products,
        'avg_carbon': avg_carbon,
    }
    return render(request, 'dairy/dairy.html', context)
