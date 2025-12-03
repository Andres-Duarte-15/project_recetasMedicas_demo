from django.db import models

class Medicamento(models.Model):
    nombre_medicamento = models.CharField(max_length=100)
    concentracion = models.CharField(max_length=50)  # Ej: "175mg"
    fecha_vencimiento = models.DateField()
    stock = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.nombre_medicamento} ({self.concentracion})"