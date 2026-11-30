from django.db import models
class Exam(models.Model):
    subject=models.CharField(max_length=255)
    marks=models.IntegerField(max_length=255)
    status=models.CharField(max_length=255)

# Create your models here.
