# -*- coding: utf-8 -*-
"""
Script de configuracion inicial del proyecto Rocky Point Riders MC.
Ejecutar con: python setup_inicial.py
"""
import os
import sys
import django

# Fix encoding for Windows console
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'proyecto_motos_club.settings')
django.setup()

from django.contrib.auth.models import User
from django.core.management import call_command
from django.utils import timezone
from datetime import timedelta, date

from app_motos_club.models import Motociclista, Evento


def crear_migraciones():
    print("\n[>>] Aplicando migraciones...")
    call_command('makemigrations', '--no-input', verbosity=0)
    call_command('migrate', '--no-input', verbosity=0)
    print("   [OK] Migraciones aplicadas.")


def crear_admin():
    print("\n[>>] Configurando superusuario...")
    if User.objects.filter(username='admin').exists():
        print("   [INFO] El usuario 'admin' ya existe.")
        return User.objects.get(username='admin')

    admin = User.objects.create_superuser(
        username='admin',
        email='admin@rockypointriders.mx',
        password='admin',
        first_name='Administrador',
        last_name='Club',
    )
    print("   [OK] Superusuario creado: admin / admin")
    return admin


def crear_perfil_admin(admin_user):
    print("\n[>>] Creando perfil del administrador...")
    if hasattr(admin_user, 'motociclista'):
        print("   [INFO] El perfil ya existe.")
        return

    perfil = Motociclista(
        usuario=admin_user,
        telefono='+52 644 123 4567',
        fecha_nacimiento=date(1985, 3, 15),
        direccion='Calle Alamo 123, Col. Centro',
        ciudad='Cd. Obregon',
        estado='Sonora',
        codigo_postal='85000',
        marca_moto='Harley-Davidson',
        modelo_moto='Road King',
        anio_moto=2020,
        color_moto='Negro brillante',
        placas='ADM-001',
        numero_socio='RPR-001',
        categoria='fundador',
        estado_membresia='activo',
        cuota_pagada=True,
        tipo_sangre='O+',
        alergias='Ninguna',
        enfermedades_cronicas='Ninguna',
        medicamentos='Ninguno',
        seguro_medico='GNP Seguros',
        numero_seguro='GNP-123456',
        contacto_emergencia_nombre='Maria Garcia',
        contacto_emergencia_telefono='+52 644 987 6543',
        contacto_emergencia_parentesco='Esposa',
    )
    perfil.save()
    print("   [OK] Perfil del admin creado con QR generado.")


def crear_socio_demo():
    print("\n[>>] Creando socio de demostracion...")
    if User.objects.filter(username='demo_rider').exists():
        print("   [INFO] El socio demo ya existe.")
        return

    user = User.objects.create_user(
        username='demo_rider',
        email='rider@rockypointriders.mx',
        password='rider123',
        first_name='Carlos',
        last_name='Mendoza',
    )

    perfil = Motociclista(
        usuario=user,
        telefono='+52 644 555 1234',
        fecha_nacimiento=date(1990, 7, 22),
        direccion='Blvd. Garcia Morales 456, Col. Villa Sol',
        ciudad='Cd. Obregon',
        estado='Sonora',
        codigo_postal='85150',
        marca_moto='Honda',
        modelo_moto='Shadow 750',
        anio_moto=2019,
        color_moto='Rojo y negro',
        placas='SON-2022',
        numero_socio='RPR-042',
        categoria='miembro',
        estado_membresia='activo',
        cuota_pagada=True,
        tipo_sangre='A+',
        alergias='Penicilina',
        enfermedades_cronicas='Ninguna',
        medicamentos='Ninguno',
        seguro_medico='IMSS',
        numero_seguro='IMSS-789012',
        contacto_emergencia_nombre='Ana Mendoza',
        contacto_emergencia_telefono='+52 644 777 8888',
        contacto_emergencia_parentesco='Madre',
    )
    perfil.save()
    print("   [OK] Socio demo creado: demo_rider / rider123")


def crear_eventos():
    print("\n[>>] Creando eventos de ejemplo...")
    if Evento.objects.exists():
        print("   [INFO] Ya existen eventos.")
        return

    eventos = [
        {
            'titulo': 'Rodada Mensual - Sierra de Alamos',
            'descripcion': 'Rodada mensual hacia la Sierra de Alamos. Salida a las 8:00 AM. Distancia: 180 km.',
            'tipo': 'rodada',
            'fecha': timezone.now() + timedelta(days=12),
            'lugar': 'Plaza Mayor, Cd. Obregon',
        },
        {
            'titulo': 'Reunion General del Club',
            'descripcion': 'Reunion mensual de socios para revisar actividades y proximas rodadas.',
            'tipo': 'reunion',
            'fecha': timezone.now() + timedelta(days=5),
            'lugar': 'Local del Club - Blvd. Rodolfo Elias Calles',
        },
        {
            'titulo': 'Concentracion Sonora Riders 2026',
            'descripcion': 'Concentracion anual de motociclistas de todo Sonora. Tres dias de convivencia.',
            'tipo': 'concentracion',
            'fecha': timezone.now() + timedelta(days=45),
            'lugar': 'Hermosillo, Sonora',
        },
        {
            'titulo': 'Rodada Solidaria - Juguetes',
            'descripcion': 'Rodada de beneficencia para recolectar juguetes para el DIF municipal.',
            'tipo': 'caridad',
            'fecha': timezone.now() + timedelta(days=25),
            'lugar': 'Hospital del Nino y la Mujer, Cd. Obregon',
        },
    ]

    for ev_data in eventos:
        Evento.objects.create(**ev_data)

    print(f"   [OK] {len(eventos)} eventos creados.")


def mostrar_resumen():
    print("\n" + "=" * 60)
    print("   ROCKY POINT RIDERS MC - CONFIGURACION COMPLETA")
    print("=" * 60)
    print(f"   Total socios:  {Motociclista.objects.count()}")
    print(f"   Total eventos: {Evento.objects.count()}")
    print("\n   ACCESOS:")
    print("   Admin Panel: http://127.0.0.1:8000/admin-panel/")
    print("   Django Admin: http://127.0.0.1:8000/admin/")
    print("   Login:       http://127.0.0.1:8000/login/")
    print("   Home:        http://127.0.0.1:8000/")
    print("\n   Usuarios:")
    print("   admin / admin  (administrador)")
    print("   demo_rider / rider123  (socio demo)")
    print("\n   Para iniciar el servidor:")
    print("   python manage.py runserver")
    print("=" * 60 + "\n")


if __name__ == '__main__':
    crear_migraciones()
    admin = crear_admin()
    crear_perfil_admin(admin)
    crear_socio_demo()
    crear_eventos()
    mostrar_resumen()
