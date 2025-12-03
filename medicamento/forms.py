from django import forms
from .models import Medicamento

class AgregarStockForm(forms.Form):
    medicamento = forms.ModelChoiceField(queryset=Medicamento.objects.all())
    cantidad = forms.IntegerField(min_value=1, label="Cantidad recibida")