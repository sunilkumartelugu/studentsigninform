from django.shortcuts import render
from .models import stuRegister
from django.http import HttpResponse

from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User

from django.contrib.auth.hashers import make_password, check_password

# Create your views here.
def StudentRegister(request):
    if request.method == 'POST':
        name = request.POST.get('StuName')
        email = request.POST.get('Stumail')
        address = request.POST.get('StuAddress')
        password = request.POST.get('password')
        conf_pass = request.POST.get('confirm_password')
        if password == conf_pass:
            ecry_pass = make_password(password)
            if email in stuRegister.objects.filter(Stu_Email = email):
                stuRegister.objects.create(Stu_Name=name,Stu_Email=email,Stu_Address = address,password=ecry_pass)
                return HttpResponse('My login page')
            return HttpResponse('User Already Exists')
        return HttpResponse('Password does not match with Confirm password')

    return render(request,'StuRegisterform.html')

def StudentLogin(request):
    if request.method == 'POST':
        email = request.POST.get('StuEmail')
        password = request.POST.get('StuPassword')
        conf_pass = request.POST.get('confirm_password')
        if password == conf_pass:
            try:
                record = stuRegister.objects.get(Stu_Email=email)
                if record:
                    if check_password(password, record.password):
                        return HttpResponse('Login Successful')
                    return HttpResponse('password incorrect')
            except Exception:
                return HttpResponse('User not registered, try again...')
        return HttpResponse('Invalid password')
    return render(request, 'StuLogin.html')
