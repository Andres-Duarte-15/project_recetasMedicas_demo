from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.login_usuario, name="login_usuario"),
    path("logout/", views.logout_usuario, name="logout_usuario"),
    path("dashboard/medico/", views.dashboard_medico, name="dashboard_medico"),
]