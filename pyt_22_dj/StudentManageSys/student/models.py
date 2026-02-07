from django.db import models

# Create your models here.

class stuRegister(models.Model):
    Stu_Name = models.CharField(max_length=50)
    Stu_Email = models.EmailField()
    Stu_Address = models.CharField(max_length=150)
    password = models.CharField(max_length=4)

    def __str__(self):
        return self.Stu_Name
