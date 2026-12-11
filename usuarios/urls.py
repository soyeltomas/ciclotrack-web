from django.urls import path
from . import views

urlpatterns = [
    path('', views.vista_acceso, name='login'),
    path('mapa/', views.mapa_principal, name='mapa_principal'),
    path('rutas/', views.calcular_ruta, name='calcular_ruta'),
    path('tracking/', views.tracking_activo, name='tracking_activo'),
    path('historial/', views.historial_recorridos, name='historial'),
    path('panel-admin/', views.panel_administrador, name='panel_admin'),
    path('salir/', views.cerrar_sesion, name='logout'),
]
