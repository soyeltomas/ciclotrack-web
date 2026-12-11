from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario, Recorrido, RutaOficial, PuntoRiesgo

#Register your models here.

@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    list_display = ('email', 'username', 'rol', 'is_active', 'is_staff')
    list_filter = ('rol', 'is_active', 'is_staff')
    search_fields = ('email', 'username')
    ordering = ('email',)

    fieldsets = UserAdmin.fieldsets + (
        ('Rol en CicloTrack', {'fields': ('rol',)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Rol en CicloTrack', {'fields': ('email', 'rol')}),
    )


@admin.register(Recorrido)
class RecorridoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'usuario', 'distancia_km', 'duracion_min', 'estado_sincronizacion', 'fecha')
    list_filter = ('estado_sincronizacion',)


@admin.register(RutaOficial)
class RutaOficialAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'distancia_km', 'nivel_seguridad', 'estado', 'fecha_propuesta')
    list_filter = ('estado',)


@admin.register(PuntoRiesgo)
class PuntoRiesgoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'tipo_incidente', 'ubicacion', 'estado', 'fecha_reporte')
    list_filter = ('estado', 'tipo_incidente')
