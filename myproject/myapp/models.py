from django.db import models

# Create your models here.

class Recipe(models.Model):
    cuisine = models.CharField(max_length=200)
    title = models.CharField(max_length=100)
    rating = models.FloatField()
    prep_time=models.IntegerField()
    cook_time=models.IntegerField()
    total_time=models.IntegerField()
    description=models.CharField(max_length=1000)
    nutrients=models.JSONField()
    serves=models.CharField(max_length=600)

