from django.shortcuts import render, redirect
from .models import Student
from django.contrib import messages
# Create your views here.


def index(request):
    data = Student.objects.all()
    context = {"data": data}
    return render(request, "index.html", context)


def insertData(request):
    data = Student.objects.all()
    context = {"data":data}
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        number = request.POST.get('number')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        print(name)
        query = Student(name=name,email=email,number=number,age=age,gender=gender)
        query.save()
        messages.info(request,"Data Inserted Successfully")
        return redirect("/")

    return render(request, "index.html", context)


def updateData(request, id):
    if request.method == "POST":
        edit = Student.objects.get(id=id)
        edit.name = request.POST['name']
        edit.email = request.POST['email']
        edit.number = request.POST['number']
        edit.age = request.POST['age']
        edit.gender = request.POST['gender']
        edit.save()
        messages.warning(request, "Data Updated Successfully")
        return redirect("/")

    data = Student.objects.get(id=id)
    context = {"data": data}
    return render(request, "update.html", context)


def deleteData(request, id):
    data = Student.objects.get(id=id)
    data.delete()
    messages.error(request, "Data Deleted Successfully")
    return redirect("/")
