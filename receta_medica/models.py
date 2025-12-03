from django.db import models
from django.utils import timezone
from usuarios.models import Usuario
from medicamento.models import Medicamento

class RecetaMedica(models.Model):
    ESTADOS = (
        ("Emitida", "Emitida"),
        ("Dispensada", "Dispensada"),
        ("Anulada", "Anulada"),
    )

    medico = models.ForeignKey(
        Usuario,
        on_delete=models.SET_NULL,
        null=True,
        related_name="recetas_emitidas"
    )
    paciente = models.ForeignKey(
        Usuario,
        on_delete=models.SET_NULL,
        null=True,
        related_name="recetas_paciente"
    )

    nombreMedico = models.CharField(max_length=100)
    nombrePaciente = models.CharField(max_length=100)

    fechaEmision = models.DateTimeField(default=timezone.now)
    estado = models.CharField(max_length=20, choices=ESTADOS, default="Emitida")

    def __str__(self):
        return f"Receta {self.id} - {self.nombrePaciente} ({self.estado})"


class RecetaMedicamento(models.Model):
    receta = models.ForeignKey(
        RecetaMedica,
        on_delete=models.CASCADE,
        related_name="items"
    )
    medicamento = models.ForeignKey(Medicamento, on_delete=models.PROTECT)
    dosis = models.CharField(max_length=100)
    duracion = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.medicamento.nombreMedicamento} ({self.dosis})"
