# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Usuario, Doctor, Paciente, Atencion
from .decorators import rol_requerido
from .forms import DoctorForm, PacienteForm, AtencionForm

# ============ VISTAS GENERALES ============

def inicio(request):
    """Vista principal que redirige según el rol del usuario"""
    if request.user.is_authenticated:
        if request.user.rol == 'admin':
            return redirect('panel_admin')
        elif request.user.rol == 'doctor':
            return redirect('panel_doctor')
        elif request.user.rol == 'paciente':
            return redirect('panel_paciente')
    return redirect('iniciar_sesion')


def acceso_denegado(request):
    """Vista cuando el usuario no tiene permisos"""
    return render(request, 'acceso_denegado.html')


# ============ VISTAS DE AUTENTICACIÓN ============

def vista_login(request):
    """Vista para iniciar sesión en el sistema"""
    if request.method == 'POST':
        nombre_usuario = request.POST.get('username')
        contrasena = request.POST.get('password')
        usuario = authenticate(request, username=nombre_usuario, password=contrasena)
        if usuario is not None:
            login(request, usuario)
            return redirect('inicio')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos')
    return render(request, 'login.html')


def vista_logout(request):
    """Vista para cerrar sesión"""
    logout(request)
    return redirect('iniciar_sesion')


# ============ VISTAS ADMINISTRADOR ============

class MixinAdminRequerido(UserPassesTestMixin):
    """Mixin para verificar que el usuario sea administrador"""
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.rol == 'admin'

    def handle_no_permission(self):
        return redirect('acceso_denegado')


@login_required
@rol_requerido('admin')
def panel_administrador(request):
    """Panel de control del administrador"""
    contexto = {
        'total_doctores': Doctor.objects.count(),
        'total_pacientes': Paciente.objects.count(),
        'total_atenciones': Atencion.objects.count(),
    }
    return render(request, 'admin_panel_administrador.html', contexto)


# ---- Gestión Doctores ----
class ListaDoctoresVista(LoginRequiredMixin, MixinAdminRequerido, ListView):
    model = Doctor
    template_name = 'admin_lista_doctores.html'
    context_object_name = 'doctores'
    paginate_by = 10


class CrearDoctorVista(LoginRequiredMixin, MixinAdminRequerido, CreateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'admin_doctor_form.html'
    success_url = reverse_lazy('lista_doctores')


class EditarDoctorVista(LoginRequiredMixin, MixinAdminRequerido, UpdateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'admin_doctor_form.html'
    success_url = reverse_lazy('lista_doctores')


class EliminarDoctorVista(LoginRequiredMixin, MixinAdminRequerido, DeleteView):
    model = Doctor
    template_name = 'admin_eliminar_doctor.html'
    success_url = reverse_lazy('lista_doctores')


# ---- Gestión Pacientes ----
class ListaPacientesVista(LoginRequiredMixin, MixinAdminRequerido, ListView):
    model = Paciente
    template_name = 'admin_lista_paciente.html'
    context_object_name = 'pacientes'
    paginate_by = 10


class CrearPacienteVista(LoginRequiredMixin, MixinAdminRequerido, CreateView):
    model = Paciente
    form_class = PacienteForm
    template_name = 'admin_paciente_form.html'
    success_url = reverse_lazy('lista_pacientes')


class EditarPacienteVista(LoginRequiredMixin, MixinAdminRequerido, UpdateView):
    model = Paciente
    form_class = PacienteForm
    template_name = 'admin_paciente_form.html'
    success_url = reverse_lazy('lista_pacientes')


class EliminarPacienteVista(LoginRequiredMixin, MixinAdminRequerido, DeleteView):
    model = Paciente
    template_name = 'admin_eliminar_paciente.html'
    success_url = reverse_lazy('lista_pacientes')


# ---- Gestión Atenciones ----
class ListaAtencionesVista(LoginRequiredMixin, MixinAdminRequerido, ListView):
    model = Atencion
    template_name = 'admin_lista_atencion.html'
    context_object_name = 'atenciones'
    paginate_by = 10


class CrearAtencionVista(LoginRequiredMixin, MixinAdminRequerido, CreateView):
    model = Atencion
    form_class = AtencionForm
    template_name = 'admin_atencion_form.html'
    success_url = reverse_lazy('lista_atenciones')


class EditarAtencionVista(LoginRequiredMixin, MixinAdminRequerido, UpdateView):
    model = Atencion
    form_class = AtencionForm
    template_name = 'admin_atencion_form.html'
    success_url = reverse_lazy('lista_atenciones')


class EliminarAtencionVista(LoginRequiredMixin, MixinAdminRequerido, DeleteView):
    model = Atencion
    template_name = 'admin_eliminar_atencion.html'
    success_url = reverse_lazy('lista_atenciones')


# ============ VISTAS DOCTOR ============

@login_required
@rol_requerido('doctor')
def panel_doctor(request):
    doctor = request.user.doctor
    mis_atenciones = Atencion.objects.filter(doctor=doctor)
    ids_pacientes = mis_atenciones.values_list('paciente', flat=True).distinct()
    mis_pacientes = Paciente.objects.filter(id__in=ids_pacientes)

    contexto = {
        'total_atenciones': mis_atenciones.count(),
        'total_pacientes': mis_pacientes.count(),
        'atenciones_recientes': mis_atenciones[:5],
    }
    return render(request, 'doctor_panel_doctor.html', contexto)


@login_required
@rol_requerido('doctor')
def pacientes_doctor(request):
    doctor = request.user.doctor
    ids_pacientes = Atencion.objects.filter(doctor=doctor).values_list('paciente', flat=True).distinct()
    pacientes = Paciente.objects.filter(id__in=ids_pacientes)
    return render(request, 'doctor_pacientes.html', {'pacientes': pacientes})


@login_required
@rol_requerido('doctor')
def atenciones_doctor(request):
    doctor = request.user.doctor
    atenciones = Atencion.objects.filter(doctor=doctor)
    return render(request, 'doctor_atenciones.html', {'atenciones': atenciones})


# ============ VISTAS PACIENTE ============

@login_required
@rol_requerido('paciente')
def panel_paciente(request):
    paciente = request.user.paciente
    mis_atenciones = Atencion.objects.filter(paciente=paciente)
    contexto = {
        'total_atenciones': mis_atenciones.count(),
        'atenciones_recientes': mis_atenciones[:5],
    }
    return render(request, 'paciente_panel_pacientes.html', contexto)


@login_required
@rol_requerido('paciente')
def atenciones_paciente(request):
    paciente = request.user.paciente
    atenciones = Atencion.objects.filter(paciente=paciente)
    return render(request, 'paciente_atenciones.html', {'atenciones': atenciones})
