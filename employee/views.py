from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Employees
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login ,logout
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required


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
        password = request.POST.get('password')

        # Create a new Employee object and save it to the database
        # employee = Employee(name=name, email=email, department=department, salary=salary)
        # employee.save()

        Employees.objects.create(
            name=name,
            email=email,
            department=department,
            salary=salary
        )

        User.objects.create_user(
            username=name,
            password=password,
        )

        return redirect('employee:login')  # Redirect to the home page after successful creation

    return render(request, 'register.html')  # Render the form for creating an employee

def view_employees(request):
    employees = Employees.objects.all()
    return render(request, 'view_employees.html', {'employees': employees})

def edit_employee(request, employee_id): 
    employee= get_object_or_404(Employees, id=employee_id)
    if request.method=='POST':
        employee.name=request.POST.get('name')
        employee.email=request.POST.get('email')
        employee.department=request.POST.get('department')
        employee.salary=request.POST.get('salary')
        employee.password=request.POST.get('password')
        employee.save()

        return redirect('employee:view_employees')
    return render(request, 'edit_employee.html', {'employee': employee})

@login_required
def delete_employee(request, employee_id):
    if request.method == 'POST':
        if request.user.is_superuser:
            employee = get_object_or_404(Employees, id=employee_id)
            employee.delete()
    return redirect('employee:view_employees')
     
def user_login(request):
    if request.method =='POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            # login(request,user)     
            return redirect('employee:view_employees')  
        else:
            return render(request, 'login.html', {'error': 'Invalid username or password'})
    return render(request, 'login.html')

def user_logout(request):
    logout(request)
    return redirect('employee:login')