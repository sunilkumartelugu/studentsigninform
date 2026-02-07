from django.shortcuts import render,redirect
from .models import EmployeeData

from django.contrib import messages
def mymessages(request):
    messages.success(request,'My messages are working successfully!')
    return redirect('contact')


# Create your views here.
from django.http import HttpResponse

def myHome(request):
    record = {
            'name' : 'Uma',
            'age' : 25,
            'mobile' : 45678987623
        }
    # record = [
    #     {
    #         'name' : 'Uma',
    #         'age' : 25,
    #         'mobile' : 45678987623
    #     },
    #     {
    #         'name' : "krish",
    #         'age' : 27,
    #         'mobile' : 8765434567
    #     }
        
    #     ]
    return render(request,'home.html',{'Records' :record})


def mynavbar(request):
    return render(request,'navbar.html')

def about(request):
    return render(request,'about.html')

def index(request):
    return render(request,'index.html')

def contact(request):
    return render(request,'contact.html')
def services(request):
    return render(request,'services.html')


def display_emp(request):
    records = EmployeeData.objects.all()
    return render(request,'display_emp_data.html',{'Records' :records})


def get_emp_byId(request,id):
    record = EmployeeData.objects.filter(id = id)
    return render(request, 'Employee_record.html',{'Records' : record})


def writeEmp(request):
    
    EmployeeData.objects.create(Emp_name = "Vamsi",Emp_age = 36,Emp_mail = "narayan@gmail.com",Emp_address = "Hyd",Emp_Salary = 50000)
    # records = EmployeeData.objects.all() 
    # return render(request,'display_emp_data.html',{'Records' :records})
    #return display_emp(request)
    return redirect('display_emp')#URN

def EmpInput(request):
    if request.method == 'POST':
        name = request.POST.get('empName')
        age = request.POST.get('empage')
        email = request.POST.get('empmail')
        address = request.POST.get('empAddress')
        salary = request.POST.get('empSalary')
        EmployeeData.objects.create(Emp_name = name,Emp_age = age,Emp_mail = email,Emp_address = address ,Emp_Salary = salary)
        return redirect('display_emp')
    return render(request,'EmployeeInput.html')


def deleteEmp(request, id):
    record = EmployeeData.objects.get(id = id)
    record.delete()
    return redirect('display_emp')


def updateEmp(request,id):
    record = EmployeeData.objects.get(id = id)
    if request.method == 'POST':
        emp_name = request.POST.get('empName')
        Emp_age = request.POST.get('empage')
        Emp_mail = request.POST.get('empmail')
        Emp_address = request.POST.get('empAddress')
        Emp_Salary = request.POST.get('empSalary')
        if emp_name:
            record.Emp_name = emp_name
        if Emp_age:
            record.Emp_age = Emp_age
        if Emp_mail:
            record.Emp_mail = Emp_mail
        if Emp_address:
            record.Emp_address = Emp_address
        if Emp_Salary:
            record.Emp_Salary = Emp_Salary
        record.save()
        messages.info(request,'My data updated successfully!')
        return redirect('display_emp')
    return render(request,'updateEmp.html',{'record' : record})

