# cafe/models.py
from django.db import models

class LightFood(models.Model):
    item_name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
def __str__(self):
        return f"{self.item_name} - ₹{self.price}"
class HeavyFood(models.Model):
    item_name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
def __str__(self):
        return f"{self.item_name} - ₹{self.price}"
class Chapati(models.Model):
    item_name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
def __str__(self):
        return f"{self.item_name} - ₹{self.price}"
class Drink(models.Model):
    item_name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
def __str__(self):
        return f"{self.item_name} - ₹{self.price}"
    
