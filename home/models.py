from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    address = models.TextField(null=True)
    
    
class Product(models.Model):
    prname = models.CharField(max_length=100)
    price = models.IntegerField()
    
class Car(models.Model):
    carname = models.CharField(max_length=100)
    price = models.IntegerField()
    
class Bike(models.Model):
    bikename = models.CharField(max_length=100)
    price = models.IntegerField()   
class Bus(models.Model):
    busname = models.CharField(max_length=100)
    price = models.IntegerField()