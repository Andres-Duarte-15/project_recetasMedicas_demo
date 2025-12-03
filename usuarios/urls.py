from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.login_usuario, name="login_usuario"),
    path("logout/", views.logout_usuario, name="logout_usuario"),
    path('medico/dashboard/', views.medico_dashboard, name='medico_dashboard'),
    path('medico/pacientes/', views.medico_pacientes, name='medico_pacientes'),
    path('medico/paciente/<int:paciente_id>/', views.medico_paciente_detalle, name='medico_paciente_detalle'),
]