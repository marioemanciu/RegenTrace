from django.db.models.signals import post_migrate
from django.dispatch import receiver
from django.core.management import call_command
import os

@receiver(post_migrate)
def load_initial_data(sender, **kwargs):
    """Automatically load fixture data after migrations"""
    if sender.name == 'vegetable':
        # Check if data already exists
        from .models import VegetableProduct
        if VegetableProduct.objects.count() == 0:
            # Only load if no data exists
            fixture_path = os.path.join(os.path.dirname(__file__), 'fixtures', 'initial_data.json')
            if os.path.exists(fixture_path):
                call_command('loaddata', 'initial_data', app_label='vegetable')
                print("✅ Vegetable data loaded automatically!")