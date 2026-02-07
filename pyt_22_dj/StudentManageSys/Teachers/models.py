from django.db import models

# Create your models here.
# <QuerySet [<EmployeeData: kishan111@gmail.com>, 
#            <EmployeeData: kumari@gmail.com>, 
#            <EmployeeData: venn@gmail.com>]>

class EmployeeData(models.Model):
    Emp_name = models.CharField(max_length=50)
    Emp_age = models.IntegerField()
    Emp_mail = models.EmailField()
    Emp_address = models.CharField(max_length=150)
    Emp_Salary = models.FloatField()

    def __str__(self):
        return self.Emp_mail


class Entertainment(models.Model):
    title = models.CharField(max_length=100)
    uploaded_at = models.TimeField(auto_now_add=True)
    image = models.ImageField(upload_to='image/')
    audio = models.FileField(upload_to='audio/')
    video = models.FileField(upload_to='video/')

    def __str__(self):
        return self.image.name