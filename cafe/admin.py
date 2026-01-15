from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Drink,Chapati,HeavyFood,LightFood

admin.site.register(LightFood)
admin.site.register(HeavyFood)
admin.site.register(Chapati)
admin.site.register(Drink)
