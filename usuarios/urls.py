from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.login_usuario, name="login_usuario"),
    path("logout/", views.logout_usuario, name="logout_usuario"),
    path("pacientes/", views.listar_pacientes, name="listar_pacientes"),
    path("dashboard/medico/", views.dashboard_medico, name="dashboard_medico"),
    path("dashboard/paciente/", views.dashboard_paciente, name="dashboard_paciente"),
    path("dashboard/farmaceutico/", views.dashboard_farmaceutico, name="dashboard_farmaceutico"),

]