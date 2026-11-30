from django.db import models
class Student (models.Model):
    firstname = models.CharField(max_length=225)
    lastname = models.CharField(max_length=225)
    phone = models.IntegerField(null=True)
    joined_data = models.DateField(null=True)

    

# Create your models here.
