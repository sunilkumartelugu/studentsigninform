from django.urls import path,include

from . import views

urlpatterns = [
    path('updateEmp/<int:id>/',views.updateEmp,name='updateEmp'),
    path('deleteEmp/<int:id>/',views.deleteEmp,name = 'deleteEmp'),

    path("empInput/",views.EmpInput,name = 'empInput'),



    path('',views.display_emp,name = 'display_emp'),
    path('display_emp_byId/<int:id>/',views.get_emp_byId,name='emp_by_val'),
    path('writeEmp/',views.writeEmp),


    path("home/",views.myHome,name= 'home'),
    path("navbar/", views.mynavbar),
    path("about/", views.about,name = 'about'),
    path("index/", views.index,name = 'index'),
    path('contact/', views.contact,name = 'contact'),
    path('services/', views.services,name = 'services'),

    path('mymessages/',views.mymessages),
]