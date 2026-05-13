from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.utils import timezone
from .models import Motociclista, Evento
from .forms import (
    LoginForm, RegistroUsuarioForm, MotociclistaForm,
    MotociclistaAdminForm, EditarUsuarioForm, EventoForm
)


# ─────────────────────────────────────────────────────────────────────────────
#  HOME
# ─────────────────────────────────────────────────────────────────────────────
def home(request):
    """Vista pública del club Rocky Point Riders con info y próximos eventos."""
    proximos_eventos = Evento.objects.filter(
        activo=True, fecha__gte=timezone.now()
    ).order_by('fecha')[:6]
    total_socios = Motociclista.objects.filter(estado_membresia='activo').count()
    context = {
        'proximos_eventos': proximos_eventos,
        'total_socios': total_socios,
    }
    return render(request, 'app_motos_club/home.html', context)


# ─────────────────────────────────────────────────────────────────────────────
#  AUTENTICACIÓN
# ─────────────────────────────────────────────────────────────────────────────
def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    form = LoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = authenticate(
            request,
            username=form.cleaned_data['username'],
            password=form.cleaned_data['password'],
        )
        if user:
            login(request, user)
            messages.success(request, f'¡Bienvenido de vuelta, {user.first_name or user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')

    return render(request, 'app_motos_club/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    messages.info(request, 'Has cerrado sesión correctamente.')
    return redirect('home')


# ─────────────────────────────────────────────────────────────────────────────
#  DASHBOARD
# ─────────────────────────────────────────────────────────────────────────────
@login_required
def dashboard(request):
    """Panel principal del usuario autenticado."""
    try:
        perfil = request.user.motociclista
    except Motociclista.DoesNotExist:
        perfil = None

    proximos_eventos = Evento.objects.filter(
        activo=True, fecha__gte=timezone.now()
    ).order_by('fecha')[:5]

    eventos_usuario = []
    if perfil:
        eventos_usuario = perfil.eventos_inscritos.filter(fecha__gte=timezone.now()).order_by('fecha')

    return render(request, 'app_motos_club/dashboard.html', {
        'perfil': perfil,
        'proximos_eventos': proximos_eventos,
        'eventos_usuario': eventos_usuario,
    })


# ─────────────────────────────────────────────────────────────────────────────
#  LISTA DE SOCIOS (para motociclistas autenticados)
# ─────────────────────────────────────────────────────────────────────────────
@login_required
def lista_socios(request):
    """Lista de todos los motociclistas activos (visible para cualquier socio)."""
    socios = Motociclista.objects.filter(
        estado_membresia='activo'
    ).select_related('usuario').order_by('categoria', 'usuario__last_name')
    return render(request, 'app_motos_club/lista_socios.html', {'socios': socios})


# ─────────────────────────────────────────────────────────────────────────────
#  PERFIL PROPIO
# ─────────────────────────────────────────────────────────────────────────────
@login_required
def mi_perfil(request):
    """Ver y editar el perfil propio del usuario."""
    try:
        perfil = request.user.motociclista
    except Motociclista.DoesNotExist:
        messages.warning(request, 'Aún no tienes un perfil completo. Por favor completa tu información.')
        return redirect('completar_perfil')

    return render(request, 'app_motos_club/mi_perfil.html', {'perfil': perfil})


@login_required
def editar_mi_perfil(request):
    """Edición del perfil propio (cualquier usuario puede editar el suyo)."""
    try:
        perfil = request.user.motociclista
    except Motociclista.DoesNotExist:
        perfil = None

    if request.method == 'POST':
        user_form = EditarUsuarioForm(request.POST, instance=request.user)
        perfil_form = MotociclistaForm(request.POST, request.FILES, instance=perfil)

        if user_form.is_valid() and perfil_form.is_valid():
            user_form.save()
            nuevo_perfil = perfil_form.save(commit=False)
            nuevo_perfil.usuario = request.user
            nuevo_perfil.save()
            messages.success(request, '¡Perfil actualizado correctamente!')
            return redirect('mi_perfil')
    else:
        user_form = EditarUsuarioForm(instance=request.user)
        perfil_form = MotociclistaForm(instance=perfil)

    return render(request, 'app_motos_club/editar_perfil.html', {
        'user_form': user_form,
        'perfil_form': perfil_form,
        'titulo': 'Editar Mi Perfil',
    })


@login_required
def cambiar_password(request):
    from django.contrib.auth.forms import PasswordChangeForm
    from django.contrib.auth import update_session_auth_hash

    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  # Important!
            messages.success(request, 'Tu contraseña ha sido actualizada exitosamente.')
            return redirect('mi_perfil')
        else:
            messages.error(request, 'Por favor corrige los errores abajo.')
    else:
        form = PasswordChangeForm(request.user)

    return render(request, 'app_motos_club/cambiar_password.html', {
        'form': form
    })


@login_required
def completar_perfil(request):
    """Completar perfil para usuarios sin perfil aún."""
    if hasattr(request.user, 'motociclista'):
        return redirect('mi_perfil')

    if request.method == 'POST':
        perfil_form = MotociclistaForm(request.POST, request.FILES)
        if perfil_form.is_valid():
            perfil = perfil_form.save(commit=False)
            perfil.usuario = request.user
            perfil.save()
            messages.success(request, '¡Perfil creado exitosamente! Tu QR médico ha sido generado.')
            return redirect('dashboard')
    else:
        perfil_form = MotociclistaForm()

    return render(request, 'app_motos_club/editar_perfil.html', {
        'perfil_form': perfil_form,
        'user_form': EditarUsuarioForm(instance=request.user),
        'titulo': 'Completar Mi Perfil',
    })


# ─────────────────────────────────────────────────────────────────────────────
#  GESTIÓN DE USUARIOS (SOLO ADMIN)
# ─────────────────────────────────────────────────────────────────────────────
def admin_required(view_func):
    """Decorador que restringe el acceso sólo a administradores."""
    @login_required
    def wrapper(request, *args, **kwargs):
        if not request.user.is_staff:
            messages.error(request, 'Acceso denegado. Solo administradores.')
            return redirect('dashboard')
        return view_func(request, *args, **kwargs)
    return wrapper


@admin_required
def admin_panel(request):
    """Panel de administración del club."""
    socios = Motociclista.objects.select_related('usuario').all()
    usuarios_sin_perfil = User.objects.filter(
        motociclista__isnull=True, is_superuser=False
    )
    total_activos = socios.filter(estado_membresia='activo').count()
    total_inactivos = socios.filter(estado_membresia='inactivo').count()
    cuotas_pendientes = socios.filter(cuota_pagada=False, estado_membresia='activo').count()

    eventos = Evento.objects.all().order_by('-fecha')

    return render(request, 'app_motos_club/admin_panel.html', {
        'socios': socios,
        'usuarios_sin_perfil': usuarios_sin_perfil,
        'total_activos': total_activos,
        'total_inactivos': total_inactivos,
        'cuotas_pendientes': cuotas_pendientes,
        'eventos': eventos,
    })


@admin_required
def alta_usuario(request):
    """Alta de nuevo usuario (solo cuenta)."""
    if request.method == 'POST':
        user_form = RegistroUsuarioForm(request.POST)

        if user_form.is_valid():
            nuevo_user = user_form.save()
            messages.success(
                request,
                f'Usuario {nuevo_user.get_full_name()} creado exitosamente. Debe iniciar sesión para completar su perfil.'
            )
            return redirect('admin_panel')
    else:
        user_form = RegistroUsuarioForm()

    return render(request, 'app_motos_club/alta_usuario.html', {
        'user_form': user_form,
    })


@admin_required
def editar_usuario(request, user_id):
    """Editar cualquier usuario (solo admin)."""
    usuario = get_object_or_404(User, pk=user_id)
    try:
        perfil = usuario.motociclista
    except Motociclista.DoesNotExist:
        perfil = None

    if request.method == 'POST':
        user_form = EditarUsuarioForm(request.POST, instance=usuario)
        perfil_form = MotociclistaAdminForm(request.POST, request.FILES, instance=perfil)

        if user_form.is_valid() and perfil_form.is_valid():
            user_form.save()
            nuevo_perfil = perfil_form.save(commit=False)
            nuevo_perfil.usuario = usuario
            nuevo_perfil.save()
            messages.success(request, f'Usuario {usuario.get_full_name()} actualizado.')
            return redirect('admin_panel')
    else:
        user_form = EditarUsuarioForm(instance=usuario)
        perfil_form = MotociclistaAdminForm(instance=perfil)

    return render(request, 'app_motos_club/editar_usuario_admin.html', {
        'user_form': user_form,
        'perfil_form': perfil_form,
        'usuario': usuario,
        'perfil': perfil,
    })


@admin_required
def baja_usuario(request, user_id):
    """Dar de baja (desactivar) o eliminar un usuario."""
    usuario = get_object_or_404(User, pk=user_id)

    if request.method == 'POST':
        accion = request.POST.get('accion', 'desactivar')
        if accion == 'eliminar':
            nombre = usuario.get_full_name() or usuario.username
            usuario.delete()
            messages.success(request, f'Usuario {nombre} eliminado permanentemente.')
        else:
            try:
                usuario.motociclista.estado_membresia = 'inactivo'
                usuario.motociclista.save()
            except Motociclista.DoesNotExist:
                pass
            usuario.is_active = False
            usuario.save()
            messages.success(request, f'Usuario {usuario.get_full_name()} dado de baja.')
        return redirect('admin_panel')

    return render(request, 'app_motos_club/confirmar_baja.html', {'usuario': usuario})


# ─────────────────────────────────────────────────────────────────────────────
#  FICHA MÉDICA PÚBLICA (accesible por QR)
# ─────────────────────────────────────────────────────────────────────────────
def ficha_emergencia(request, user_id):
    """Vista pública optimizada para móviles con datos médicos de emergencia."""
    usuario = get_object_or_404(User, pk=user_id)
    try:
        perfil = usuario.motociclista
    except Motociclista.DoesNotExist:
        return render(request, 'app_motos_club/emergencia_sin_perfil.html', {'usuario': usuario})

    return render(request, 'app_motos_club/ficha_emergencia.html', {
        'perfil': perfil,
        'usuario': usuario,
    })

@admin_required
def restablecer_password(request, user_id):
    """Restablece la contraseña de un usuario a 'rockypoint123'"""
    usuario = get_object_or_404(User, pk=user_id)
    if request.method == 'POST':
        usuario.set_password('rockypoint123')
        usuario.save()
        messages.success(request, f'Contraseña de {usuario.username} restablecida a "rockypoint123".')
        return redirect('admin_panel')
    return render(request, 'app_motos_club/confirmar_reset_password.html', {'usuario': usuario})


@admin_required
def crear_evento(request):
    """Crear un nuevo evento."""
    if request.method == 'POST':
        form = EventoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Evento creado exitosamente.')
            return redirect('admin_panel')
    else:
        form = EventoForm()
    return render(request, 'app_motos_club/crear_evento.html', {'form': form, 'titulo': 'Crear Evento'})


@login_required
def inscribir_evento(request, evento_id):
    """Inscripción a eventos."""
    evento = get_object_or_404(Evento, pk=evento_id)
    try:
        perfil = request.user.motociclista
    except Motociclista.DoesNotExist:
        messages.error(request, 'Debes completar tu perfil antes de inscribirte a eventos.')
        return redirect('completar_perfil')

    if perfil.estado_membresia != 'activo':
        messages.error(request, 'Tu membresía no está activa.')
        return redirect('dashboard')
    
    if not perfil.cuota_pagada:
        messages.error(request, 'Debes tener la cuota pagada para inscribirte a eventos.')
        return redirect('dashboard')

    if request.method == 'POST':
        if perfil in evento.asistentes.all():
            evento.asistentes.remove(perfil)
            messages.success(request, 'Te has dado de baja del evento.')
        else:
            if evento.cupo_maximo and evento.asistentes.count() >= evento.cupo_maximo:
                messages.error(request, 'El evento está lleno.')
            else:
                evento.asistentes.add(perfil)
                messages.success(request, 'Inscripción exitosa al evento.')
        return redirect('dashboard')
    
    return redirect('home')

def imprimir_qr(request, user_id):
    """Vista para imprimir el QR tipo sticker."""
    usuario = get_object_or_404(User, pk=user_id)
    try:
        perfil = usuario.motociclista
    except Motociclista.DoesNotExist:
        return redirect('home')
    return render(request, 'app_motos_club/imprimir_qr.html', {'perfil': perfil})

