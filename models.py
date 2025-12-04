from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.TextField(max_length=39)
    email = models.EmailField(unique=True)
    department= models.CharField(max_length=100)
    salary = models.PositiveIntegerField()
    date_joined = models.DateField()
    
    def __str__(self):
        return self.name