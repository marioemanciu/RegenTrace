from django.db import models

class GrainFarm(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=100)
    award = models.CharField(max_length=200, default="None")

    def __str__(self):
        return self.name

# Create your models here.
