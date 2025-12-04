from django.shortcuts import render, redirect, get_object_or_404
from django.forms import modelformset_factory
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from usuarios.decorators import medico_required, farmaceutico_required, paciente_required
from .models import RecetaMedica, RecetaMedicamento
from .forms import RecetaForm, RecetaMedicamentoForm


@medico_required
def crear_receta(request):
    MedicamentoFormSet = modelformset_factory(
        RecetaMedicamento,
        form=RecetaMedicamentoForm,
        extra=1,
        can_delete=True
    )

    if request.method == "POST":
        receta_form = RecetaForm(request.POST)
        formset = MedicamentoFormSet(request.POST)

        if receta_form.is_valid() and formset.is_valid():
            receta = receta_form.save(commit=False)

            # Asignar médico
            receta.medico = request.user.usuario
            receta.nombreMedico = f"{request.user.first_name} {request.user.last_name}"

            # Asignar paciente desde el formulario
            paciente = receta_form.cleaned_data["paciente"]
            receta.paciente = paciente
            receta.nombrePaciente = f"{paciente.user.first_name} {paciente.user.last_name}"

            receta.save()

            # Guardar medicamentos
            for f in formset:
                if f.cleaned_data:
                    item = f.save(commit=False)
                    item.receta = receta
                    item.save()

            messages.success(request, "Receta creada correctamente.")
            return redirect("listar_recetas_medico")

    else:
        receta_form = RecetaForm()
        formset = MedicamentoFormSet(queryset=RecetaMedicamento.objects.none())

    return render(request, "receta_medica/crear_receta.html", {
        "form": receta_form,
        "formset": formset
    })


@medico_required
def listar_recetas_medico(request):
    recetas = RecetaMedica.objects.filter(medico=request.user.usuario)
    return render(request, "receta_medica/listar_recetas_medico.html", {"recetas": recetas})


@paciente_required
def listar_recetas_paciente(request):
    recetas = RecetaMedica.objects.filter(paciente=request.user.usuario)
    return render(request, "receta_medica/listar_recetas_paciente.html", {"recetas": recetas})


@farmaceutico_required
def listar_recetas_farmaceutico(request):
    recetas = RecetaMedica.objects.filter(estado="Emitida")
    return render(request, "receta_medica/listar_recetas_farmaceutico.html", {"recetas": recetas})

@login_required
def detalle_receta(request, receta_id):
    receta = get_object_or_404(RecetaMedica, id=receta_id)

    # Seguridad: solo el médico que la emitió, el paciente dueño o un farmacéutico pueden verla
    if not(
        request.user != receta.paciente
        or request.user != receta.medico
        or request.user.usuario.rol != "farmaceutico"
    ):
        return render(request, "usuarios/no_autorizado.html")

    items = receta.items.all()  # medicamentos de la receta

    return render(
        request,
        "receta_medica/detalle_receta.html",
        {
            "receta": receta,
            "items": items
        }
    )

@farmaceutico_required
def dispensar_receta(request, receta_id):
    receta = get_object_or_404(RecetaMedica, id=receta_id)

    if receta.estado != "Emitida":
        messages.error(request, "La receta ya fue procesada.")
        return redirect("listar_recetas_farmaceutico")

    # Verificar stock
    for item in receta.items.all():
        if item.medicamento.stock <= 0:
            messages.error(request, f"No hay stock suficiente para {item.medicamento.nombreMedicamento}.")
            return redirect("detalle_receta", receta_id)

    # Descontar stock
    for item in receta.items.all():
        medicamento = item.medicamento
        medicamento.stock -= 1
        medicamento.save()

    receta.estado = "Dispensada"
    receta.save()

    messages.success(request, "Medicamentos entregados correctamente.")
    return redirect("listar_recetas_farmaceutico")

@medico_required
def anular_receta(request, receta_id):
    receta = get_object_or_404(RecetaMedica, id=receta_id)
    receta.estado = "Anulada"
    receta.save()
    messages.success(request, "Receta anulada.")
    return redirect("listar_recetas_medico")

@farmaceutico_required
def buscar_receta(request):
    receta = None
    rut_buscar = request.GET.get("rut")

    if rut_buscar:
        receta = RecetaMedica.objects.filter(
            paciente__rut=rut_buscar
        ).order_by('-fechaEmision')

    return render(request, "receta_medica/buscar_receta.html", {
        "recetas": receta,
        "rut": rut_buscar
    })

@farmaceutico_required
def detalle_receta_farmaceutico(request, receta_id):
    receta = get_object_or_404(RecetaMedica, id=receta_id)
    return render(request, "receta_medica/detalle_receta_farmaceutico.html", {
        "receta": receta
    })

