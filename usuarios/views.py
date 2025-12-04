from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from usuarios.decorators import medico_required, farmaceutico_required, paciente_required
from django.contrib import messages
from .forms import LoginForm
from .models import Usuario
from receta_medica.models import RecetaMedica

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
@medico_required
def dashboard_medico(request):
    # Validar que el usuario tenga el rol correcto
    if not hasattr(request.user, "usuario") or request.user.usuario.rol != "medico":
        return redirect("login_usuario")  # o tu vista 403

    # Filtrar recetas emitidas por este médico
    recetas = RecetaMedica.objects.filter(medico=request.user.usuario)

    return render(request, "usuarios/medico_dashboard.html", {
        "recetas": recetas
    })

@login_required
@paciente_required
def dashboard_paciente(request):
    return render(request, "usuarios/paciente_dashboard.html")

@login_required
@farmaceutico_required
def dashboard_farmaceutico(request):
    return render(request, "usuarios/farmaceutico_dashboard.html")

@login_required
@medico_required
def listar_pacientes(request):
    pacientes = Usuario.objects.filter(rol="paciente")
    return render(request, "usuarios/listar_pacientes.html", {"pacientes": pacientes})
