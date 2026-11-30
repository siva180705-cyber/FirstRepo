from django.shortcuts import render,redirect,get_object_or_404
from .models import Employee

def add_employee(request):
    if request.mothod =='POST':
      name = request.POST.get('name')
      age = request.POST.get('age')
      salary = request.POST.get('salary')
      department = request.POST.get('department')
      Employee.objects.create(
         name=name,
         age=age,
         salary=salary,
         department=department

      )
      return redirect('employee_list')
    return render(request, 'employeeapp/employee_form.html')    
# Create your views here.
