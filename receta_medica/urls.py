from django.urls import path
from . import views

urlpatterns = [
    path("crear/", views.crear_receta, name="crear_receta"),
    path("medico/", views.listar_recetas_medico, name="listar_recetas_medico"),
    path("paciente/", views.listar_recetas_paciente, name="listar_recetas_paciente"),
    path("farmaceutico/", views.listar_recetas_farmaceutico, name="listar_recetas_farmaceutico"),
    path("buscar/", views.buscar_receta, name="buscar_receta"),
    path("detalle/<int:receta_id>/", views.detalle_receta, name="detalle_receta"),
    path("detalle/farmaceutico/<int:receta_id>/", views.detalle_receta_farmaceutico, name="detalle_receta_farmaceutico"),
    path("dispensar/<int:receta_id>/", views.dispensar_receta, name="dispensar_receta"),
    path("anular/<int:receta_id>/", views.anular_receta, name="anular_receta"),
]
