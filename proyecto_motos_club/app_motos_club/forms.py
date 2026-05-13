from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Motociclista, Evento


class LoginForm(forms.Form):
    username = forms.CharField(
        label='Usuario',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Nombre de usuario',
            'id': 'id_username_login',
        })
    )
    password = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': '••••••••',
            'id': 'id_password_login',
        })
    )


class RegistroUsuarioForm(UserCreationForm):
    first_name = forms.CharField(
        label='Nombre(s)', max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre(s)'})
    )
    last_name = forms.CharField(
        label='Apellidos', max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellidos'})
    )
    email = forms.EmailField(
        label='Correo Electrónico',
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@ejemplo.com'})
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de usuario'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': '••••••••'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': '••••••••'})
        self.fields['password1'].label = 'Contraseña'
        self.fields['password2'].label = 'Confirmar Contraseña'


class MotociclistaForm(forms.ModelForm):
    class Meta:
        model = Motociclista
        exclude = ['usuario', 'codigo_qr', 'fecha_ingreso', 'numero_socio', 'categoria', 'estado_membresia', 'cuota_pagada']
        widgets = {
            # Personal
            'foto': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'documento_identidad': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: INE, V-00000'}),
            'sexo': forms.Select(attrs={'class': 'form-select'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+52 644 000 0000'}),
            'telefono_habitacion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Opcional'}),
            'telefono_alternativo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Opcional'}),
            'fecha_nacimiento': forms.DateInput(format='%Y-%m-%d', attrs={'class': 'form-control', 'type': 'date'}),
            'lugar_nacimiento': forms.TextInput(attrs={'class': 'form-control'}),
            'pais_nacimiento': forms.TextInput(attrs={'class': 'form-control'}),
            'curp': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'CURP (18 caracteres)'}),
            'rfc': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'RFC'}),
            # Dirección
            'direccion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Calle, Número'}),
            'barrio': forms.TextInput(attrs={'class': 'form-control'}),
            'ciudad': forms.TextInput(attrs={'class': 'form-control'}),
            'estado': forms.TextInput(attrs={'class': 'form-control'}),
            'pais': forms.TextInput(attrs={'class': 'form-control'}),
            'codigo_postal': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '00000'}),
            # Profesionales
            'ocupacion': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono_trabajo': forms.TextInput(attrs={'class': 'form-control'}),
            'email_trabajo': forms.EmailInput(attrs={'class': 'form-control'}),
            # Moto
            'marca_moto': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Harley-Davidson'}),
            'modelo_moto': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Sportster 883'}),
            'anio_moto': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '2020'}),
            'color_moto': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Negro'}),
            'placas': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ABC-1234'}),
            'numero_serie': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'VIN / Número de Serie'}),
            # Membresía
            'categoria': forms.Select(attrs={'class': 'form-select'}),
            'estado_membresia': forms.Select(attrs={'class': 'form-select'}),
            'cuota_pagada': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            # Médico
            'tipo_sangre': forms.Select(attrs={'class': 'form-select'}),
            'alergias': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Ninguna'}),
            'enfermedades_cronicas': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Ninguna'}),
            'medicamentos': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Ninguno'}),
            'seguro_medico': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del seguro'}),
            'numero_seguro': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Número de póliza'}),
            # Emergencia
            'contacto_emergencia_nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre completo'}),
            'contacto_emergencia_parentesco': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Esposa, Madre'}),
            'contacto_emergencia_direccion': forms.TextInput(attrs={'class': 'form-control'}),
            'contacto_emergencia_barrio': forms.TextInput(attrs={'class': 'form-control'}),
            'contacto_emergencia_ciudad': forms.TextInput(attrs={'class': 'form-control'}),
            'contacto_emergencia_pais': forms.TextInput(attrs={'class': 'form-control'}),
            'contacto_emergencia_telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+52 644 000 0000'}),
            'contacto_emergencia2_nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'contacto_emergencia2_telefono': forms.TextInput(attrs={'class': 'form-control'}),
            # Documentos
            'documentos_vehiculo': forms.FileInput(attrs={'class': 'form-control', 'accept': '.pdf,image/*'}),
            'foto_identificacion': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            # Legal
            'acepto_liberacion_responsabilidad': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'acepto_tratamiento_datos': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'acepto_permiso_fotografias': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'firma_conformidad': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Escribe tu nombre completo como firma'}),
        }


class MotociclistaAdminForm(forms.ModelForm):
    """Formulario para que administradores gestionen la membresía."""
    class Meta:
        model = Motociclista
        fields = ['numero_socio', 'categoria', 'estado_membresia', 'cuota_pagada']
        widgets = {
            'numero_socio': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'RPR-001'}),
            'categoria': forms.Select(attrs={'class': 'form-select'}),
            'estado_membresia': forms.Select(attrs={'class': 'form-select'}),
            'cuota_pagada': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class EditarUsuarioForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'first_name': 'Nombre(s)',
            'last_name': 'Apellidos',
            'email': 'Correo Electrónico',
        }

class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        exclude = ['asistentes', 'creado_en', 'activo']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'tipo': forms.Select(attrs={'class': 'form-select'}),
            'fecha': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'lugar': forms.TextInput(attrs={'class': 'form-control'}),
            'imagen': forms.FileInput(attrs={'class': 'form-control'}),
            'cupo_maximo': forms.NumberInput(attrs={'class': 'form-control'}),
        }

