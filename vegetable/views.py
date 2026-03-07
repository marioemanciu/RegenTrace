from django.shortcuts import render
from datetime import date, timedelta

def vegetable(request):
    """Vegetable page with hardcoded data - NO DATABASE NEEDED"""
    
    # Hardcoded vegetables - add/edit/remove as needed
    vegetables = [
        {
            'name': 'Potato',
            'variety': 'Rooster',
            'farm_name': 'Glenmore Organic Farm',
            'farm_location': 'County Cork',
            'soil_carbon': 4.2,
            'harvest_date': date.today(),
            'waste': 8.5,
            'water': 15000,
            'pesticide_free': True,
            'pollinator_friendly': True,
            'compost': True,
        },
        {
            'name': 'Carrot',
            'variety': 'Nantes',
            'farm_name': 'Glenmore Organic Farm',
            'farm_location': 'County Cork',
            'soil_carbon': 3.8,
            'harvest_date': date.today() - timedelta(days=2),
            'waste': 6.2,
            'water': 12000,
            'pesticide_free': True,
            'pollinator_friendly': True,
            'compost': True,
        },
        {
            'name': 'Kale',
            'variety': 'Curly',
            'farm_name': 'Glenmore Organic Farm',
            'farm_location': 'County Cork',
            'soil_carbon': 5.1,
            'harvest_date': date.today() - timedelta(days=3),
            'waste': 7.8,
            'water': 9000,
            'pesticide_free': True,
            'pollinator_friendly': True,
            'compost': True,
        },
        {
            'name': 'Tomato',
            'variety': 'Cherry',
            'farm_name': 'Glenmore Organic Farm',
            'farm_location': 'County Cork',
            'soil_carbon': 4.5,
            'harvest_date': date.today() - timedelta(days=1),
            'waste': 9.1,
            'water': 18000,
            'pesticide_free': True,
            'pollinator_friendly': True,
            'compost': True,
        },
    ]
    
    # Calculate statistics
    week_ago = date.today() - timedelta(days=7)
    recent_count = sum(1 for v in vegetables if v['harvest_date'] >= week_ago)
    
    context = {
        'vegetables': vegetables,
        'total_vegetables': len(vegetables),
        'recent_harvests': recent_count,
    }
    
    return render(request, 'vegetable/vegetable.html', context)