from django.urls import path
from . import views

urlpatterns = [
    # URLs Generales
    path('', views.inicio, name='inicio'),
    path('login/', views.vista_login, name='iniciar_sesion'),
    path('logout/', views.vista_logout, name='cerrar_sesion'),
    path('acceso-denegado/', views.acceso_denegado, name='acceso_denegado'),
    
    # URLs Administrador
    path('panel/', views.panel_administrador, name='panel_admin'),
    
    # Gestión de Doctores
    path('panel/doctores/', views.ListaDoctoresVista.as_view(), name='lista_doctores'),
    path('panel/doctores/crear/', views.CrearDoctorVista.as_view(), name='crear_doctor'),
    path('panel/doctores/<int:pk>/editar/', views.EditarDoctorVista.as_view(), name='editar_doctor'),
    path('panel/doctores/<int:pk>/eliminar/', views.EliminarDoctorVista.as_view(), name='eliminar_doctor'),
    
    # Gestión de Pacientes
    path('panel/pacientes/', views.ListaPacientesVista.as_view(), name='lista_pacientes'),
    path('panel/pacientes/crear/', views.CrearPacienteVista.as_view(), name='crear_paciente'),
    path('panel/pacientes/<int:pk>/editar/', views.EditarPacienteVista.as_view(), name='editar_paciente'),
    path('panel/pacientes/<int:pk>/eliminar/', views.EliminarPacienteVista.as_view(), name='eliminar_paciente'),
    
    # Gestión de Atenciones
    path('panel/atenciones/', views.ListaAtencionesVista.as_view(), name='lista_atenciones'),
    path('panel/atenciones/crear/', views.CrearAtencionVista.as_view(), name='crear_atencion'),
    path('panel/atenciones/<int:pk>/editar/', views.EditarAtencionVista.as_view(), name='editar_atencion'),
    path('panel/atenciones/<int:pk>/eliminar/', views.EliminarAtencionVista.as_view(), name='eliminar_atencion'),
    
    # URLs Doctor
    path('doctor/panel/', views.panel_doctor, name='panel_doctor'),
    path('doctor/pacientes/', views.pacientes_doctor, name='pacientes_doctor'),
    path('doctor/atenciones/', views.atenciones_doctor, name='atenciones_doctor'),
    
    # URLs Paciente
    path('paciente/panel/', views.panel_paciente, name='panel_paciente'),
    path('paciente/atenciones/', views.atenciones_paciente, name='atenciones_paciente'),
]