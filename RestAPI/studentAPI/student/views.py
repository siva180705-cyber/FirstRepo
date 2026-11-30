from django.shortcuts import render
from rest_framework import viewsets
from .models import Student
from .serializers import studentserializer
class studentViewSet(viewsets.ModelViewSet):
    queryset=Student.objects.all()
    serializer_class=studentserializer

# Create your views here.
