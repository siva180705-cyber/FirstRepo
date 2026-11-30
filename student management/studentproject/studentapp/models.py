from django.db import models
class Student(models.Model):
    Name =models.CharField(max_length=100)
    Email = models.EmailField()
    Department = models.CharField(max_length=100)
    Salary = models.IntegerField()
    def __str__(self):
        return self.Name

# Create your models here.