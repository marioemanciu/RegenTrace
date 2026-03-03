from django.db import models

class Farm(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    certification = models.CharField(max_length=100)
    soil_health_score = models.IntegerField()
    biodiversity_rating = models.IntegerField()
    organic_since = models.DateField()
    description = models.TextField()
    
    def __str__(self):
        return self.name

class VegetableProduct(models.Model):
    name = models.CharField(max_length=100)
    variety = models.CharField(max_length=100)
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE)
    
    # ADD THIS LINE for photos
    
    soil_carbon_level = models.DecimalField(max_digits=5, decimal_places=2)
    soil_microbe_activity = models.CharField(max_length=10)
    compost_used = models.BooleanField(default=True)
    cover_cropping = models.BooleanField(default=True)
    harvest_date = models.DateField()
    processing_date = models.DateField(null=True, blank=True)
    distribution_date = models.DateField(null=True, blank=True)
    retail_arrival_date = models.DateField(null=True, blank=True)
    harvest_yield_kg = models.DecimalField(max_digits=10, decimal_places=2)
    waste_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    waste_cause = models.TextField(blank=True)
    water_usage_liters = models.DecimalField(max_digits=10, decimal_places=2)
    pesticide_free = models.BooleanField(default=True)
    pollinator_friendly = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.name} - {self.variety}"
    
    @property
    def is_recent_harvest(self):
        from datetime import date, timedelta
        if self.harvest_date:
            return (date.today() - self.harvest_date) <= timedelta(days=7)
        return False