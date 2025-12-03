from django import forms
from .models import RecetaMedica, RecetaMedicamento
from usuarios.models import Usuario
from medicamento.models import Medicamento


class RecetaForm(forms.ModelForm):
    paciente = forms.ModelChoiceField(
        queryset=Usuario.objects.filter(rol="paciente"),
        label="Paciente"
    )

    class Meta:
        model = RecetaMedica
        fields = ["paciente"]

class RecetaMedicamentoForm(forms.ModelForm):
    medicamento = forms.ModelChoiceField(
        queryset=Medicamento.objects.all(),
        label="Medicamento"
    )

    class Meta:
        model = RecetaMedicamento
        fields = ["medicamento", "dosis", "duracion"]

