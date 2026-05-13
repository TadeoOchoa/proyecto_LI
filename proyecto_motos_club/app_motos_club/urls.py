from django.urls import path
from . import views

urlpatterns = [
    # Públicas
    path('', views.home, name='home'),
    path('emergencia/<int:user_id>/', views.ficha_emergencia, name='ficha_emergencia'),

    # Autenticación
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Usuario autenticado
    path('dashboard/', views.dashboard, name='dashboard'),
    path('socios/', views.lista_socios, name='lista_socios'),
    path('perfil/', views.mi_perfil, name='mi_perfil'),
    path('perfil/editar/', views.editar_mi_perfil, name='editar_mi_perfil'),
    path('perfil/completar/', views.completar_perfil, name='completar_perfil'),
    path('perfil/cambiar-password/', views.cambiar_password, name='cambiar_password'),

    # Administración
    path('admin-panel/', views.admin_panel, name='admin_panel'),
    path('admin-panel/alta/', views.alta_usuario, name='alta_usuario'),
    path('admin-panel/editar/<int:user_id>/', views.editar_usuario, name='editar_usuario'),
    path('admin-panel/baja/<int:user_id>/', views.baja_usuario, name='baja_usuario'),
    path('admin-panel/restablecer-password/<int:user_id>/', views.restablecer_password, name='restablecer_password'),
    path('admin-panel/crear-evento/', views.crear_evento, name='crear_evento'),
    path('eventos/inscribir/<int:evento_id>/', views.inscribir_evento, name='inscribir_evento'),
    path('imprimir-qr/<int:user_id>/', views.imprimir_qr, name='imprimir_qr'),
]
