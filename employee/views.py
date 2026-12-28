from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Employees

def home(request):
    return render(request, 'index.html')

def admin(request):
    return HttpResponse("Hello, welcome to the Admin Management System!")

def alterpage(request):
    return redirect('admin_page')

def blog(request):
    return render(request, 'blog.html')
    
def post_page(request, post_id):
    return render(request, 'post.html', {'post_id': post_id})

def create_employee(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        department = request.POST.get('department')
        salary = request.POST.get('salary')

        # Create a new Employee object and save it to the database
        # employee = Employee(name=name, email=email, department=department, salary=salary)
        # employee.save()

        Employees.objects.create(
            name=name,
            email=email,
            department=department,
            salary=salary
        )

        return redirect('employee:create_employee')  # Redirect to the home page after successful creation

    return render(request, 'register.html')  # Render the form for creating an employee

def view_employees(request):
    employees = Employees.objects.all()
    return render(request, 'view_employees.html', {'employees': employees})