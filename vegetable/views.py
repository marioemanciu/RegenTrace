from django.shortcuts import render
from datetime import date, timedelta

def vegetable(request):
    """Vegetable page with hardcoded data - NO DATABASE NEEDED"""
    
    # ===========================================
    # HARDCODED VEGETABLE DATA
    # ===========================================
    # You can easily add, remove, or edit vegetables here
    vegetables = [
        {
            'name': 'Potato',
            'variety': 'Rooster',
            'farm_name': 'Glenmore Organic Farm',
            'farm_location': 'County Cork',
            'soil_carbon': 4.2,
            'harvest_date': date.today(),  # Today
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
            'harvest_date': date.today() - timedelta(days=2),  # 2 days ago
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
            'harvest_date': date.today() - timedelta(days=3),  # 3 days ago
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
            'harvest_date': date.today() - timedelta(days=1),  # Yesterday
            'waste': 9.1,
            'water': 18000,
            'pesticide_free': True,
            'pollinator_friendly': True,
            'compost': True,
        },
        {
            'name': 'Onion',
            'variety': 'Red',
            'farm_name': 'Glenmore Organic Farm',
            'farm_location': 'County Cork',
            'soil_carbon': 3.2,
            'harvest_date': date.today() - timedelta(days=5),  # 5 days ago
            'waste': 5.5,
            'water': 8000,
            'pesticide_free': True,
            'pollinator_friendly': True,
            'compost': True,
        },
        {
            'name': 'Pepper',
            'variety': 'Bell',
            'farm_name': 'Glenmore Organic Farm',
            'farm_location': 'County Cork',
            'soil_carbon': 4.0,
            'harvest_date': date.today() - timedelta(days=4),  # 4 days ago
            'waste': 7.2,
            'water': 11000,
            'pesticide_free': True,
            'pollinator_friendly': True,
            'compost': True,
        },
    ]
    
    # ===========================================
    # CALCULATE STATISTICS
    # ===========================================
    today = date.today()
    week_ago = today - timedelta(days=7)
    
    # Count recent harvests (last 7 days)
    recent_count = 0
    for veg in vegetables:
        if veg['harvest_date'] >= week_ago:
            recent_count += 1
    
    # Prepare data for template
    context = {
        'vegetables': vegetables,
        'total_vegetables': len(vegetables),
        'recent_harvests': recent_count,
    }
    
    return render(request, 'vegetable/vegetable.html', context)