from django.shortcuts import render
from .models import Movie
def home (request):
    data = Movie.objects.all()
    return render(request,'HOME.html',{'movies':data})


# Create your views here.
