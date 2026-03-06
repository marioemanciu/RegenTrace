from django.db import migrations
from django.core.management import call_command
import os

def load_fixture(apps, schema_editor):
    """Load initial vegetable data"""
    fixture_path = os.path.join(os.path.dirname(__file__), '../fixtures/initial_data.json')
    if os.path.exists(fixture_path):
        call_command('loaddata', 'initial_data', app_label='vegetable')

class Migration(migrations.Migration):
    dependencies = [
        ('vegetable', '0001_initial'),  # Your first migration
    ]

    operations = [
        migrations.RunPython(load_fixture),
    ]