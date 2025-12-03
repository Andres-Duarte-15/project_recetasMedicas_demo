from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from functools import wraps


def rol_requerido(roles_permitidos):
    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def wrapper(request, *args, **kwargs):
            usuario = request.user

            # Verificar si tiene perfil Usuario
            if not hasattr(usuario, "usuario"):
                return redirect("no_autorizado")

            # Verificar rol
            if usuario.usuario.rol not in roles_permitidos:
                return redirect("no_autorizado")

            return view_func(request, *args, **kwargs)

        return wrapper
    return decorator


# Decorators específicos por rol
def medico_required(view_func):
    return rol_requerido(["medico"])(view_func)


def paciente_required(view_func):
    return rol_requerido(["paciente"])(view_func)


def farmaceutico_required(view_func):
    return rol_requerido(["farmaceutico"])(view_func)


def admin_required(view_func):
    return rol_requerido(["admin"])(view_func)
