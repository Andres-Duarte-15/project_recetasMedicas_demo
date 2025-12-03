from django.urls import path
from . import views

urlpatterns = [
    path("listar/", views.listar_medicamentos, name="listar_medicamentos"),
    path("agregar-stock/", views.agregar_stock, name="agregar_stock"),
]
