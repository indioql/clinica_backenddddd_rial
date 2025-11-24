from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    """Modelo de usuario extendido con roles"""
    ROLES = (
        ('admin', 'Administrador'),
        ('doctor', 'Doctor'),
        ('paciente', 'Paciente'),
    )
    
    rol = models.CharField(max_length=10, choices=ROLES, default='paciente')
    
    def __str__(self):
        return f"{self.username} - {self.get_rol_display()}"


class Doctor(models.Model):
    """Modelo para doctores del sistema"""
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE, related_name='doctor')
    especialidad = models.CharField(max_length=100)
    telefono = models.CharField(max_length=15)
    
    def __str__(self):
        return f"Dr. {self.usuario.get_full_name()} - {self.especialidad}"
    
    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctores"


class Paciente(models.Model):
    """Modelo para pacientes del sistema"""
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE, related_name='paciente')
    fecha_nacimiento = models.DateField()
    direccion = models.TextField()
    
    def __str__(self):
        return self.usuario.get_full_name()
    
    class Meta:
        verbose_name = "Paciente"
        verbose_name_plural = "Pacientes"


class Atencion(models.Model):
    """Modelo para registrar atenciones médicas"""
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='atenciones')
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name='atenciones')
    fecha = models.DateTimeField(auto_now_add=True)
    descripcion = models.TextField()
    diagnostico = models.TextField()
    
    def __str__(self):
        return f"Atención de {self.paciente} por {self.doctor} - {self.fecha.strftime('%d/%m/%Y')}"
    
    class Meta:
        verbose_name = "Atención"
        verbose_name_plural = "Atenciones"
        ordering = ['-fecha']
