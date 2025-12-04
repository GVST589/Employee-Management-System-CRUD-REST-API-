from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from .models import Employee
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import Employeeserlializer

# ------------------- WEB CRUD -------------------

@login_required(login_url='login')
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, "employee_list.html", {"employees": employees})


@login_required(login_url='login')
def employee_create(request):
    error_message = ""

    if request.method == "POST":
        try:
            Employee.objects.create(
                name=request.POST["name"],
                email=request.POST["email"],
                department=request.POST["department"],
                salary=request.POST["salary"],
                date_joined=request.POST["date_joined"]
            )
            return redirect("employee_list")

        except IntegrityError:
            error_message = "Email already exists! Try another."

    return render(request, "employee_form.html", {"error": error_message})


@login_required(login_url='login')
def employee_update(request, id):
    employee = get_object_or_404(Employee, id=id)

    if request.method == "POST":
        try:
            employee.name = request.POST["name"]
            employee.email = request.POST["email"]
            employee.department = request.POST["department"]
            employee.salary = request.POST["salary"]
            employee.date_joined = request.POST["date_joined"]
            employee.save()
            return redirect("employee_list")

        except IntegrityError:
            return render(request, "employee_form.html",
                {"employee": employee, "error": "Email already exists!"})

    return render(request, "employee_form.html", {"employee": employee})


@login_required(login_url='login')
def employee_delete(request, id):
    employee = get_object_or_404(Employee, id=id)
    if request.method == "POST":
        employee.delete()
        return redirect("employee_list")
    return render(request, "employee_confirm_delete.html", {"employee": employee})


# ------------------- API -------------------

@api_view(['GET'])
def api_employee(request):
    employees = Employee.objects.all()
    serializer = Employeeserlializer(employees, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def api_add_employee(request):
    serializer = Employeeserlializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Employee added successfully"})
    return Response(serializer.errors)


@api_view(['PUT'])
def api_update_employee(request, id):
    employee = get_object_or_404(Employee, id=id)
    serializer = Employeeserlializer(employee, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Employee updated"})
    return Response(serializer.errors)


@api_view(['DELETE'])
def api_delete_employee(request, id):
    employee = get_object_or_404(Employee, id=id)
    employee.delete()
    return Response({"message": "Employee deleted"})
