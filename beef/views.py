from django.shortcuts import render, get_object_or_404
from core.models import Product, Farm
from django.db.models import Avg
from django.http import JsonResponse

def beef_trace(request):
    """Beef & Farm traceability page."""
    qr_code = request.GET.get('qr')
    farm_name = request.GET.get('farm')
    
    product = None
    traced_farm = None
    
    # QR code lookup for Trace Beef
    if qr_code:
        product = get_object_or_404(Product, qr_code=qr_code, type='beef')
    
    # Farm name lookup for Trace Farm
    if farm_name:
        traced_farm = Farm.objects.filter(name__icontains=farm_name).first()
    
    # Default beef products list
    beef_products = Product.objects.filter(type='beef').order_by('farm_id')
    
    context = {
        'product': product,
        'traced_farm': traced_farm,
        'beef_products': beef_products,
        'avg_carbon': beef_products.aggregate(avg=Avg('carbon_kg'))['avg'] or 0,
        'single_view': bool(qr_code or farm_name),
    }
    
    return render(request, 'beef/beef_trace.html', context)
