from django.db import models

# Create your models here.

class Farm(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100, default="Ireland")
    regen_score = models.FloatField(default=0.0)  # 0-100
    traceability = models.TextField(blank=True)
    metrics = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    TYPE_CHOICES = [
        ('beef', 'Beef'),
        ('dairy', 'Dairy'),
        ('veg', 'Vegetables'),
        ('grain', 'Grains')
    ]
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE)
    type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    grass_fed = models.BooleanField(default=False, help_text="Grass-fed beef?")
    free_range = models.BooleanField(default=False, help_text="Free-range?")
    carbon_kg = models.FloatField(default=0.0)
    biodiversity_metric = models.FloatField(default=0.0)
    shelf_life_days = models.IntegerField(null=True, blank=True)
    qr_code = models.CharField(max_length=50, blank=True)  # For grain page

    def __str__(self):
        return f"{self.get_type_display()} - {self.farm.name}"