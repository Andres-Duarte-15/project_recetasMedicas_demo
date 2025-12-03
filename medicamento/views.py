from django.shortcuts import render, get_list_or_404, redirect
from .models import Medicamento
from .forms import AgregarStockForm
from django.contrib import messages

# Create your views here.
def listar_medicamentos(request):
    medicamentos = Medicamento.objects.all()
    return render(request, "medicamento/listar_medicamentos.html", {
        "medicamentos": medicamentos
    })

def agregar_stock(request):
    if request.method == "POST":
        form = AgregarStockForm(request.POST)
        if form.is_valid():
            medicamento = form.cleaned_data["medicamento"]
            cantidad = form.cleaned_data["cantidad"]

            medicamento.stock += cantidad
            medicamento.save()

            messages.success(request, f"Stock actualizado. Nuevo stock: {medicamento.stock}")
            return redirect("listar_medicamentos")
    else:
        form = AgregarStockForm()

    return render(request, "medicamento/agregar_stock.html", {
        "form": form
    })