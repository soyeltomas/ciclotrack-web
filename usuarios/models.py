import uuid
from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):
    ROLES = (
        ('ciclista', 'Ciclista Urbano'),
        ('admin_rutas', 'Administrador de Rutas'),
        ('soporte', 'Soporte Técnico'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField('Correo electrónico', unique=True)
    rol = models.CharField('Rol del sistema', max_length=20, choices=ROLES, default='ciclista')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'

    def __str__(self):
        return f"{self.email} ({self.get_rol_display()})"


class Recorrido(models.Model):
    ESTADOS_SYNC = (
        ('sincronizado', 'Sincronizado'),
        ('sincronizando', 'Sincronizando...'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='recorridos')
    titulo = models.CharField('Nombre del recorrido', max_length=100, default='Recorrido Urbano')
    distancia_km = models.FloatField('Distancia (km)')
    duracion_min = models.IntegerField('Duración (minutos)')
    velocidad_media = models.FloatField('Velocidad media (km/h)')
    cadencia_promedio = models.IntegerField('Cadencia promedio (RPM)', default=80)
    indice_seguridad = models.FloatField('Índice de seguridad', default=0.88)
    traza_json = models.TextField('Coordenadas JSON', default='[]')
    estado_sincronizacion = models.CharField(max_length=20, choices=ESTADOS_SYNC, default='sincronizado')
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha']
        verbose_name = 'Recorrido'
        verbose_name_plural = 'Recorridos'

    def __str__(self):
        return f"{self.titulo} - {self.usuario.username} ({self.distancia_km} km)"


class RutaOficial(models.Model):
    ESTADOS = (
        ('en_revision', 'En Revisión'),
        ('aprobada', 'Aprobada'),
        ('rechazada', 'Rechazada'),
    )

    nombre = models.CharField('Nombre de la ruta', max_length=120)
    distancia_km = models.FloatField('Distancia (km)')
    nivel_seguridad = models.FloatField('Índice de seguridad', default=0.90)
    propuesto_por = models.CharField('Propuesto por', max_length=80, default='ciclistaUrbano01')
    estado = models.CharField(max_length=20, choices=ESTADOS, default='en_revision')
    fecha_propuesta = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Ruta Oficial'
        verbose_name_plural = 'Rutas Oficiales'

    def __str__(self):
        return f"{self.nombre} ({self.get_estado_display()})"


class PuntoRiesgo(models.Model):
    ESTADOS = (
        ('pendiente', 'Pendiente'),
        ('validado', 'Validado'),
        ('rechazado', 'Rechazado'),
    )

    titulo = models.CharField('Descripción del incidente', max_length=150)
    tipo_incidente = models.CharField('Tipo', max_length=60, default='Construcción')
    ubicacion = models.CharField('Ubicación', max_length=120)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')
    fecha_reporte = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Punto de Riesgo'
        verbose_name_plural = 'Puntos de Riesgo'

    def __str__(self):
        return f"{self.titulo} ({self.get_estado_display()})"
