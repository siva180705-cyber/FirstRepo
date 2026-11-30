from django.db import models
class Samsung(models.Model):
    Name=models.CharField(max_length=255)
    Price=models.IntegerField(max_length=255)
    Colour=models.CharField(max_length=255)
# Create your models here.
