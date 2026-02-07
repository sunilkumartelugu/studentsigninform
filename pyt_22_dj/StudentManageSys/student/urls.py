from django.urls import path

from . import views

urlpatterns = [
    path('StudentRegister/',views.StudentRegister,name = 'StudentRegister'),
    path('StudentLogin/', views.StudentLogin, name='StudentLogin'),
]
