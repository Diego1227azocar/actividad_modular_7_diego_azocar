from django.urls import path
from . import views
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [

    # LOGIN
    path('', LoginView.as_view(template_name='app/pages/login.html'), name='login'),

    path('login/', LoginView.as_view(template_name='app/pages/login.html'), name='login'),

    # LOGOUT
    path('logout/', LogoutView.as_view(), name='logout'),

    # REGISTRO
    path('registro/', views.registro, name='registro'),

    # DASHBOARD
    path('dashboard/', views.dashboard, name='dashboard'),

    # Pacientes
    path('pacientes/', views.lista_pacientes, name='pacientes'),
    path('pacientes/crear/', views.crear_paciente, name='crear_paciente'),
    path('pacientes/eliminar/<int:id>/', views.eliminar_paciente, name='eliminar_paciente'),
    path('pacientes/editar/<int:id>/', views.editar_paciente, name='editar_paciente'),  

    # Doctores
    path('doctores/', views.lista_doctores, name='doctores'),
    path('doctores/crear/', views.crear_doctor, name='crear_doctor'),
    path('doctores/eliminar/<int:id>/', views.eliminar_doctor, name='eliminar_doctor'),
    path('doctores/editar/<int:id>/', views.editar_doctor, name='editar_doctor'),

    # Horas médicas
    path('horas/', views.lista_horas, name='horas'),
    path('horas/crear/', views.crear_hora, name='crear_hora'),
    path('horas/eliminar/<int:id>/', views.eliminar_hora, name='eliminar_hora'),
    path('horas/editar/<int:id>/', views.editar_hora, name='editar_hora'),
]