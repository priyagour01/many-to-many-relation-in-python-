from django.db import models
# from app.models import Fuel, Vehical

# Create your models here.
class Fuel(models.Model):
    fuel_name = models.CharField(max_length=50,unique=True)
    
    def __str(self):
        return self.fuel_name

class Vehical(models.Model):
    v_name = models.CharField(max_length=50,)
    fuel_name = models.ManyToManyField(Fuel,related_name='vehical')

    def __str(self):
        return self.v_name