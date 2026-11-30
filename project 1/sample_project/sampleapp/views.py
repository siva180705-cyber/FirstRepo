from django.http import HttpResponse
from django.template import loader
def home(request):
    template = loader.get_template('myfirst.html')
    return HttpResponse(template.render())



    
    # return HttpResponse("Welcome to sample project")

# Create your views here.


