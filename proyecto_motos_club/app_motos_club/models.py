from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
import qrcode
from io import BytesIO
from django.core.files import File
import os


class Motociclista(models.Model):
    """Perfil extendido del usuario motociclista."""

    TIPO_SANGRE_CHOICES = [
        ('A+', 'A+'), ('A-', 'A-'),
        ('B+', 'B+'), ('B-', 'B-'),
        ('AB+', 'AB+'), ('AB-', 'AB-'),
        ('O+', 'O+'), ('O-', 'O-'),
    ]

    ESTADO_CHOICES = [
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo'),
        ('suspendido', 'Suspendido'),
    ]

    SEXO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Femenino'),
        ('O', 'Otro'),
    ]

    CATEGORIA_CHOICES = [
        ('fundador', 'Fundador'),
        ('miembro', 'Miembro'),
        ('prospecto', 'Prospecto'),
        ('honorario', 'Honorario'),
    ]

    # ─── Relación con usuario ───────────────────────────────────────────────
    usuario = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name='motociclista'
    )

    # ─── Datos personales (campos del formulario JotForm) ───────────────────
    foto = models.ImageField(
        upload_to='fotos/', blank=True, null=True, verbose_name='Foto de Perfil'
    )
    documento_identidad = models.CharField(
        max_length=50, blank=True, null=True, verbose_name='Documento de Identidad'
    )
    sexo = models.CharField(
        max_length=1, choices=SEXO_CHOICES, blank=True, null=True, verbose_name='Sexo'
    )
    telefono = models.CharField(max_length=20, verbose_name='Teléfono Móvil')
    telefono_habitacion = models.CharField(
        max_length=20, blank=True, null=True, verbose_name='Teléfono Habitación'
    )
    telefono_alternativo = models.CharField(
        max_length=20, blank=True, null=True, verbose_name='Teléfono Alternativo'
    )
    fecha_nacimiento = models.DateField(verbose_name='Fecha de Nacimiento')
    lugar_nacimiento = models.CharField(max_length=150, blank=True, null=True, verbose_name='Lugar de Nacimiento')
    pais_nacimiento = models.CharField(max_length=100, blank=True, null=True, verbose_name='País de Nacimiento')
    curp = models.CharField(
        max_length=18, blank=True, null=True, verbose_name='CURP'
    )
    rfc = models.CharField(
        max_length=13, blank=True, null=True, verbose_name='RFC'
    )

    # ─── Dirección ──────────────────────────────────────────────────────────
    direccion = models.CharField(max_length=255, verbose_name='Dirección de Residencia')
    barrio = models.CharField(max_length=100, blank=True, null=True, verbose_name='Colonia')
    ciudad = models.CharField(max_length=100, blank=True, null=True, verbose_name='Ciudad')
    estado = models.CharField(max_length=100, blank=True, null=True, verbose_name='Estado / Provincia')
    pais = models.CharField(max_length=100, blank=True, null=True, verbose_name='País')
    codigo_postal = models.CharField(
        max_length=10, blank=True, null=True, verbose_name='Código Postal'
    )

    # ─── Datos Profesionales ────────────────────────────────────────────────
    ocupacion = models.CharField(max_length=150, blank=True, null=True, verbose_name='Ocupación / Profesión')
    telefono_trabajo = models.CharField(max_length=20, blank=True, null=True, verbose_name='Teléfono de Trabajo')
    email_trabajo = models.EmailField(blank=True, null=True, verbose_name='Correo Electrónico Laboral')

    # ─── Datos de la motocicleta ────────────────────────────────────────────
    marca_moto = models.CharField(max_length=100, verbose_name='Marca de Moto')
    modelo_moto = models.CharField(max_length=100, verbose_name='Modelo de Moto')
    anio_moto = models.IntegerField(
        blank=True, null=True, verbose_name='Año de la Moto'
    )
    color_moto = models.CharField(
        max_length=50, blank=True, null=True, verbose_name='Color'
    )
    placas = models.CharField(max_length=20, verbose_name='Placas')
    numero_serie = models.CharField(
        max_length=50, blank=True, null=True, verbose_name='Número de Serie'
    )

    # ─── Membresía ──────────────────────────────────────────────────────────
    numero_socio = models.CharField(
        max_length=20, unique=True, blank=True, null=True, verbose_name='Número de Socio'
    )
    categoria = models.CharField(
        max_length=20, choices=CATEGORIA_CHOICES, default='prospecto', verbose_name='Categoría'
    )
    estado_membresia = models.CharField(
        max_length=20, choices=ESTADO_CHOICES, default='activo', verbose_name='Estado'
    )
    fecha_ingreso = models.DateField(
        auto_now_add=True, verbose_name='Fecha de Ingreso'
    )
    cuota_pagada = models.BooleanField(default=False, verbose_name='Cuota Anual Pagada')

    # ─── Sección Médica ─────────────────────────────────────────────────────
    tipo_sangre = models.CharField(
        max_length=5, choices=TIPO_SANGRE_CHOICES, verbose_name='Tipo de Sangre'
    )
    alergias = models.TextField(
        blank=True, null=True, verbose_name='Alergias'
    )
    enfermedades_cronicas = models.TextField(
        blank=True, null=True, verbose_name='Enfermedades Crónicas'
    )
    medicamentos = models.TextField(
        blank=True, null=True, verbose_name='Medicamentos Actuales'
    )
    seguro_medico = models.CharField(
        max_length=150, blank=True, null=True, verbose_name='Seguro Médico'
    )
    numero_seguro = models.CharField(
        max_length=50, blank=True, null=True, verbose_name='Número de Póliza'
    )

    # ─── Contacto de Emergencia ─────────────────────────────────────────────
    contacto_emergencia_nombre = models.CharField(
        max_length=150, verbose_name='Nombres y Apellidos del Contacto'
    )
    contacto_emergencia_parentesco = models.CharField(
        max_length=50, blank=True, null=True, verbose_name='Parentesco'
    )
    contacto_emergencia_direccion = models.CharField(
        max_length=255, blank=True, null=True, verbose_name='Dirección de Residencia del Contacto'
    )
    contacto_emergencia_barrio = models.CharField(max_length=100, blank=True, null=True, verbose_name='Colonia del Contacto')
    contacto_emergencia_ciudad = models.CharField(max_length=100, blank=True, null=True, verbose_name='Ciudad del Contacto')
    contacto_emergencia_pais = models.CharField(max_length=100, blank=True, null=True, verbose_name='País del Contacto')
    contacto_emergencia_telefono = models.CharField(
        max_length=20, verbose_name='Teléfono Móvil del Contacto'
    )

    contacto_emergencia2_nombre = models.CharField(
        max_length=150, blank=True, null=True, verbose_name='Nombre Segunda Alternativa de Contacto'
    )
    contacto_emergencia2_telefono = models.CharField(
        max_length=20, blank=True, null=True, verbose_name='Teléfono Móvil Segunda Alternativa'
    )

    # ─── Documentos del Vehículo ────────────────────────────────────────────
    documentos_vehiculo = models.FileField(
        upload_to='documentos/', blank=True, null=True,
        verbose_name='Documentos del Vehículo (Tarjeta, SOAT, etc.)'
    )
    foto_identificacion = models.FileField(
        upload_to='documentos/', blank=True, null=True,
        verbose_name='Foto de Identificación'
    )

    # ─── Aspecto Legal ──────────────────────────────────────────────────────
    acepto_liberacion_responsabilidad = models.BooleanField(
        default=False, verbose_name='Acepto la Liberación de Responsabilidad Social'
    )
    acepto_tratamiento_datos = models.BooleanField(
        default=False, verbose_name='Acepto la Política de Privacidad / Tratamiento de Datos'
    )
    acepto_permiso_fotografias = models.BooleanField(
        default=False, verbose_name='Acepto el Permiso de Fotografías'
    )
    firma_conformidad = models.CharField(
        max_length=150, blank=True, null=True,
        verbose_name='Firma de Conformidad (Nombre)'
    )

    # ─── Código QR ──────────────────────────────────────────────────────────
    codigo_qr = models.ImageField(
        upload_to='qrcodes/', blank=True, null=True, verbose_name='Código QR'
    )

    class Meta:
        verbose_name = 'Motociclista'
        verbose_name_plural = 'Motociclistas'
        ordering = ['usuario__last_name', 'usuario__first_name']

    def __str__(self):
        return f"{self.usuario.get_full_name()} [{self.numero_socio or 'Sin número'}]"

    def get_nombre_completo(self):
        return self.usuario.get_full_name() or self.usuario.username

    def generar_qr(self, base_url='http://127.0.0.1:8000'):
        """Genera y guarda el código QR con la URL de emergencia."""
        url = f"{base_url}/emergencia/{self.usuario.pk}/"
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )
        qr.add_data(url)
        qr.make(fit=True)
        img = qr.make_image(fill_color="#1a1a2e", back_color="white")
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        filename = f'qr_{self.usuario.pk}.png'
        self.codigo_qr.save(filename, File(buffer), save=False)
        buffer.close()

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        if is_new or not self.codigo_qr:
            self.generar_qr()
            super().save(update_fields=['codigo_qr'])


class Evento(models.Model):
    """Eventos del club Rocky Point Riders."""

    TIPO_CHOICES = [
        ('rodada', 'Rodada'),
        ('reunion', 'Reunión de Club'),
        ('concentracion', 'Concentración'),
        ('caridad', 'Evento de Caridad'),
        ('otro', 'Otro'),
    ]

    titulo = models.CharField(max_length=200, verbose_name='Título')
    descripcion = models.TextField(verbose_name='Descripción')
    tipo = models.CharField(
        max_length=20, choices=TIPO_CHOICES, default='rodada', verbose_name='Tipo'
    )
    fecha = models.DateTimeField(verbose_name='Fecha y Hora')
    lugar = models.CharField(max_length=255, verbose_name='Lugar')
    imagen = models.ImageField(
        upload_to='eventos/', blank=True, null=True, verbose_name='Imagen del Evento'
    )
    cupo_maximo = models.IntegerField(
        blank=True, null=True, verbose_name='Cupo Máximo'
    )
    asistentes = models.ManyToManyField(Motociclista, blank=True, related_name='eventos_inscritos')
    activo = models.BooleanField(default=True, verbose_name='Activo')
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Evento'
        verbose_name_plural = 'Eventos'
        ordering = ['fecha']

    def __str__(self):
        return f"{self.titulo} - {self.fecha.strftime('%d/%m/%Y')}"
