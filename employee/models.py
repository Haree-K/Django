from django.db import models

# Create your models here.
# class Employee(models.Model):
#     EmpId=models.IntegerField(unique=True) 
#     EmpName=models.CharField(max_length=30)
#     Department=models.TextField()
#     location=models.TextField()


class Employees(models.Model):
    name=models.CharField(max_length=100)   
    email=models.EmailField()
    department=models.CharField(max_length=100)
    salary=models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name
    