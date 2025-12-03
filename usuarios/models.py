from django.db import models
from django.contrib.auth.models import User

class Usuario(models.Model):
    ROLES = (
        ('paciente', 'Paciente'),
        ('medico', 'Médico'),
        ('farmaceutico', 'Farmacéutico'),
        ('admin', 'Administrador'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    rut = models.CharField(max_length=12, unique=True)
    rol = models.CharField(max_length=20, choices=ROLES)

    def __str__(self):
        return f"{self.user.username} - {self.rol}"

class Paciente(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE)

    rut = models.CharField(max_length=12, unique=True)
    nombre = models.CharField(max_length=100)
    edad = models.IntegerField()
    correo = models.EmailField()
    telefono = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.nombre} - {self.rut}"
    
class Medico(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE)

    rut = models.CharField(max_length=12, unique=True)
    nombre = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)

    def __str__(self):
        return f"Dr. {self.nombre} - {self.especialidad}"