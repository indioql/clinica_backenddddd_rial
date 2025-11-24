from django import forms
from .models import Doctor, Paciente, Atencion, Usuario


class DoctorForm(forms.ModelForm):
    """Formulario para crear/editar doctores"""
    
    # Campos del usuario
    username = forms.CharField(max_length=150, label='Nombre de usuario')
    email = forms.EmailField(label='Email')
    first_name = forms.CharField(max_length=150, label='Nombre')
    last_name = forms.CharField(max_length=150, label='Apellido')
    password = forms.CharField(widget=forms.PasswordInput, required=False, label='Contraseña')
    
    class Meta:
        model = Doctor
        fields = ['especialidad', 'telefono']
        labels = {
            'especialidad': 'Especialidad',
            'telefono': 'Teléfono',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Si estamos editando, cargar datos del usuario
        if self.instance.pk:
            self.fields['username'].initial = self.instance.usuario.username
            self.fields['email'].initial = self.instance.usuario.email
            self.fields['first_name'].initial = self.instance.usuario.first_name
            self.fields['last_name'].initial = self.instance.usuario.last_name
            self.fields['password'].required = False
            self.fields['password'].help_text = 'Dejar en blanco si no desea cambiar la contraseña'
    
    def save(self, commit=True):
        doctor = super().save(commit=False)
        
        # Crear o actualizar usuario
        if self.instance.pk:
            # Editar usuario existente
            usuario = self.instance.usuario
            usuario.username = self.cleaned_data['username']
            usuario.email = self.cleaned_data['email']
            usuario.first_name = self.cleaned_data['first_name']
            usuario.last_name = self.cleaned_data['last_name']
            
            # Solo cambiar contraseña si se proporcionó una nueva
            if self.cleaned_data['password']:
                usuario.set_password(self.cleaned_data['password'])
            
            usuario.save()
        else:
            # Crear nuevo usuario
            usuario = Usuario.objects.create_user(
                username=self.cleaned_data['username'],
                email=self.cleaned_data['email'],
                first_name=self.cleaned_data['first_name'],
                last_name=self.cleaned_data['last_name'],
                password=self.cleaned_data['password'],
                rol='doctor'
            )
            doctor.usuario = usuario
        
        if commit:
            doctor.save()
        
        return doctor


class PacienteForm(forms.ModelForm):
    """Formulario para crear/editar pacientes"""
    
    # Campos del usuario
    username = forms.CharField(max_length=150, label='Nombre de usuario')
    email = forms.EmailField(label='Email')
    first_name = forms.CharField(max_length=150, label='Nombre')
    last_name = forms.CharField(max_length=150, label='Apellido')
    password = forms.CharField(widget=forms.PasswordInput, required=False, label='Contraseña')
    
    class Meta:
        model = Paciente
        fields = ['fecha_nacimiento', 'direccion']
        labels = {
            'fecha_nacimiento': 'Fecha de Nacimiento',
            'direccion': 'Dirección',
        }
        widgets = {
            'fecha_nacimiento': forms.DateInput(attrs={'type': 'date'}),
            'direccion': forms.Textarea(attrs={'rows': 3}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Si estamos editando, cargar datos del usuario
        if self.instance.pk:
            self.fields['username'].initial = self.instance.usuario.username
            self.fields['email'].initial = self.instance.usuario.email
            self.fields['first_name'].initial = self.instance.usuario.first_name
            self.fields['last_name'].initial = self.instance.usuario.last_name
            self.fields['password'].required = False
            self.fields['password'].help_text = 'Dejar en blanco si no desea cambiar la contraseña'
    
    def save(self, commit=True):
        paciente = super().save(commit=False)
        
        # Crear o actualizar usuario
        if self.instance.pk:
            # Editar usuario existente
            usuario = self.instance.usuario
            usuario.username = self.cleaned_data['username']
            usuario.email = self.cleaned_data['email']
            usuario.first_name = self.cleaned_data['first_name']
            usuario.last_name = self.cleaned_data['last_name']
            
            # Solo cambiar contraseña si se proporcionó una nueva
            if self.cleaned_data['password']:
                usuario.set_password(self.cleaned_data['password'])
            
            usuario.save()
        else:
            # Crear nuevo usuario
            usuario = Usuario.objects.create_user(
                username=self.cleaned_data['username'],
                email=self.cleaned_data['email'],
                first_name=self.cleaned_data['first_name'],
                last_name=self.cleaned_data['last_name'],
                password=self.cleaned_data['password'],
                rol='paciente'
            )
            paciente.usuario = usuario
        
        if commit:
            paciente.save()
        
        return paciente


class AtencionForm(forms.ModelForm):
    """Formulario para crear/editar atenciones"""
    
    class Meta:
        model = Atencion
        fields = ['doctor', 'paciente', 'descripcion', 'diagnostico']
        labels = {
            'doctor': 'Doctor',
            'paciente': 'Paciente',
            'descripcion': 'Descripción',
            'diagnostico': 'Diagnóstico',
        }
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 4}),
            'diagnostico': forms.Textarea(attrs={'rows': 4}),
        }