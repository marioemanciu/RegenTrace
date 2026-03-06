from django.db import migrations
from datetime import date

def add_vegetable_data(apps, schema_editor):
    """Add vegetable data directly"""
    Farm = apps.get_model('vegetable', 'Farm')
    VegetableProduct = apps.get_model('vegetable', 'VegetableProduct')
    
    # Create farm
    farm = Farm.objects.create(
        name="Glenmore Organic Farm",
        location="County Cork",
        certification="Organic Trust Ireland",
        soil_health_score=85,
        biodiversity_rating=78,
        organic_since=date(2018, 5, 15),
        description="Family-run farm practicing regenerative agriculture"
    )
    
    # Create vegetables
    vegetables = [
        ('Potato', 'Rooster', 4.2),
        ('Carrot', 'Nantes', 3.8),
        ('Kale', 'Curly', 5.1),
        ('Tomato', 'Cherry', 4.5),
    ]
    
    for name, variety, carbon in vegetables:
        VegetableProduct.objects.create(
            name=name,
            variety=variety,
            farm=farm,
            soil_carbon_level=carbon,
            harvest_date=date.today(),
            pesticide_free=True,
            pollinator_friendly=True
        )

class Migration(migrations.Migration):
    dependencies = [
        ('vegetable', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(add_vegetable_data),
    ]