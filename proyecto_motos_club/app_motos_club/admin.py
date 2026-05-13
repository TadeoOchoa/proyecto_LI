from django.contrib import admin
from django.utils.html import format_html
from .models import Motociclista, Evento


@admin.register(Motociclista)
class MotociclistaAdmin(admin.ModelAdmin):
    list_display = [
        'get_nombre', 'numero_socio', 'categoria', 'estado_membresia',
        'marca_moto', 'placas', 'tipo_sangre', 'cuota_pagada'
    ]
    list_filter = ['categoria', 'estado_membresia', 'tipo_sangre', 'cuota_pagada']
    search_fields = [
        'usuario__first_name', 'usuario__last_name', 'usuario__email',
        'numero_socio', 'placas', 'marca_moto'
    ]
    readonly_fields = ['codigo_qr_preview', 'fecha_ingreso']

    fieldsets = (
        ('👤 Cuenta de Usuario', {
            'fields': ('usuario', 'foto', 'numero_socio', 'categoria', 'estado_membresia', 'cuota_pagada')
        }),
        ('📋 Datos Personales', {
            'fields': ('telefono', 'telefono_alternativo', 'fecha_nacimiento', 'curp', 'rfc')
        }),
        ('🏠 Dirección', {
            'fields': ('direccion', 'ciudad', 'estado', 'codigo_postal')
        }),
        ('🏍️ Motocicleta', {
            'fields': ('marca_moto', 'modelo_moto', 'anio_moto', 'color_moto', 'placas', 'numero_serie')
        }),
        ('🏥 Datos Médicos', {
            'fields': ('tipo_sangre', 'alergias', 'enfermedades_cronicas', 'medicamentos', 'seguro_medico', 'numero_seguro')
        }),
        ('🆘 Contacto de Emergencia', {
            'fields': ('contacto_emergencia_nombre', 'contacto_emergencia_telefono', 'contacto_emergencia_parentesco')
        }),
        ('📱 Código QR', {
            'fields': ('codigo_qr_preview',)
        }),
    )

    def get_nombre(self, obj):
        return obj.get_nombre_completo()
    get_nombre.short_description = 'Nombre Completo'

    def codigo_qr_preview(self, obj):
        if obj.codigo_qr:
            return format_html('<img src="{}" width="150" height="150" />', obj.codigo_qr.url)
        return 'Sin QR generado'
    codigo_qr_preview.short_description = 'Vista Previa QR'


@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'tipo', 'fecha', 'lugar', 'activo']
    list_filter = ['tipo', 'activo']
    search_fields = ['titulo', 'lugar']
