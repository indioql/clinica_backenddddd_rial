from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import redirect
from functools import wraps

def rol_requerido(*roles_permitidos):
    """Decorador para verificar que el usuario tenga un rol específicoUso: @rol_requerido('admin', 'doctor' y 'paciente')"""
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect('login')
            
            if request.user.rol in roles_permitidos:
                return view_func(request, *args, **kwargs)
            else:
                return redirect('acceso_denegado')
        
        return _wrapped_view
    return decorator


def es_admin(user):
    """Verifica si el usuario es administrador"""
    return user.is_authenticated and user.rol == 'admin'


def es_doctor(user):
    """Verifica si el usuario es doctor"""
    return user.is_authenticated and user.rol == 'doctor'


def es_paciente(user):
    """Verifica si el usuario es paciente"""
    return user.is_authenticated and user.rol == 'paciente'