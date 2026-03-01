from django.contrib import admin
from .models import Product, Farm

# Product Admin (FIXED)
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['qr_code', 'type', 'carbon_kg', 'farm', 'shelf_life_days']  # Product fields only!
    list_filter = ['type', 'farm']  # Product fields only!
    search_fields = ['qr_code', 'type']

# Farm Admin (NEW)
@admin.register(Farm)
class FarmAdmin(admin.ModelAdmin):
    list_display = ['name', 'regen_score', 'location']  # Farm fields only!
    list_editable = ['regen_score']
    search_fields = ['name']
    list_filter = ['location']
