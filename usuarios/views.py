from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Usuario, Medico, Paciente
from receta_medica.models import Receta

from .forms import LoginForm
from .models import Usuario

def login_usuario(request):
    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            rut = form.cleaned_data["rut"]
            password = form.cleaned_data["password"]
            rol_ingresado = form.cleaned_data["rol"]

            try:
                usuario = Usuario.objects.get(rut=rut)
            except Usuario.DoesNotExist:
                messages.error(request, "RUT no registrado")
                return render(request, "usuarios/login.html", {"form": form})

            # Verificar contraseña
            user = authenticate(username=usuario.user.username, password=password)

            if user is None:
                messages.error(request, "Contraseña incorrecta")
                return render(request, "usuarios/login.html", {"form": form})

            # Verificar rol
            if usuario.rol != rol_ingresado:
                messages.error(request, "El rol ingresado no coincide con el registrado")
                return render(request, "usuarios/login.html", {"form": form})

            # Autenticar
            login(request, user)

            # Redirección por rol
            if usuario.rol == "medico":
                return redirect("dashboard_medico")

            elif usuario.rol == "paciente":
                return redirect("dashboard_paciente")

            elif usuario.rol == "farmaceutico":
                return redirect("dashboard_farmaceutico")

            elif usuario.rol == "admin":
                return redirect("dashboard_admin")

    else:
        form = LoginForm()

    return render(request, "usuarios/login.html", {"form": form})

def logout_usuario(request):
    logout(request)
    return redirect("login_usuario")

@login_required
def medico_dashboard(request):
    # comprobamos que realmente sea médico
    usuario = Usuario.objects.get(user=request.user)

    if usuario.rol != "medico":
        return render(request, "usuarios/no_autorizado.html")

    return render(request, "usuarios/medico/dashboard.html")

@login_required
def medico_pacientes(request):
    # validar rol
    try:
        perfil = request.user.usuario
    except Usuario.DoesNotExist:
        return render(request, "usuarios/no_autorizado.html")

    if perfil.rol != "medico":
        return render(request, "usuarios/no_autorizado.html")

    pacientes = Paciente.objects.all().order_by("nombre")
    return render(request, "usuarios/lista_pacientes_medico.html", {"pacientes": pacientes})

@login_required
def medico_paciente_detalle(request, paciente_id):
    # validar rol
    try:
        perfil = request.user.usuario
    except Usuario.DoesNotExist:
        return render(request, "usuarios/no_autorizado.html")

    if perfil.rol != "medico":
        return render(request, "usuarios/no_autorizado.html")

    paciente = get_object_or_404(Paciente, id=paciente_id)

    # si existe modelo Receta y quieres mostrar recetas del paciente:
    recetas = []
    try:
        recetas = Receta.objects.filter(paciente__usuario__id=paciente.usuario.id).order_by("-fecha_emision")
    except Exception:
        # si receta_medica no está lista aún, lo ignoramos
        recetas = []

    return render(request, "usuarios/detalles_pacientes.html", {
        "paciente": paciente,
        "recetas": recetas
    })