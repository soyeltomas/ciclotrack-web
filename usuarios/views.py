from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseForbidden
from django.utils import timezone
from datetime import timedelta
from .forms import RegistroCiclistaForm, LoginForm
from .models import Recorrido, RutaOficial, PuntoRiesgo


def vista_acceso(request):
    if request.user.is_authenticated:
        return redirect('mapa_principal')

    form_login = LoginForm()
    form_registro = RegistroCiclistaForm()
    pestana_activa = 'login'

    if request.method == 'POST':
        accion = request.POST.get('accion')

        if accion == 'registro':
            pestana_activa = 'registro'
            form_registro = RegistroCiclistaForm(request.POST)
            if form_registro.is_valid():
                usuario = form_registro.save()
                login(request, usuario)
                return redirect('mapa_principal')
            else:
                messages.error(request, "No se pudo completar el registro. Revisa los errores en el formulario.")

        elif accion == 'login':
            pestana_activa = 'login'
            form_login = LoginForm(request.POST)

            bloqueo_hasta = request.session.get('bloqueo_hasta')
            if bloqueo_hasta:
                tiempo_desbloqueo = timezone.datetime.fromisoformat(bloqueo_hasta)
                if timezone.now() < tiempo_desbloqueo:
                    minutos_restantes = int((tiempo_desbloqueo - timezone.now()).total_seconds() // 60) + 1
                    messages.error(request, f"Acceso bloqueado por seguridad. Intenta nuevamente en {minutos_restantes} minutos.")
                    return render(request, 'acceso.html', {
                        'form_login': form_login,
                        'form_registro': form_registro,
                        'pestana_activa': pestana_activa
                    })
                else:
                    request.session['intentos_fallidos'] = 0
                    del request.session['bloqueo_hasta']

            if form_login.is_valid():
                email = form_login.cleaned_data.get('email').lower()
                password = form_login.cleaned_data.get('password')
                usuario = authenticate(request, username=email, password=password)

                if usuario is not None:
                    request.session['intentos_fallidos'] = 0
                    login(request, usuario)
                    return redirect('mapa_principal')
                else:
                    intentos = request.session.get('intentos_fallidos', 0) + 1
                    request.session['intentos_fallidos'] = intentos

                    if intentos >= 5:
                        tiempo_limite = timezone.now() + timedelta(minutes=15)
                        request.session['bloqueo_hasta'] = tiempo_limite.isoformat()
                        messages.error(request, "Has superado los 5 intentos fallidos. Acceso bloqueado por 15 minutos.")
                    else:
                        messages.error(request, "Credenciales inválidas")

    return render(request, 'acceso.html', {
        'form_login': form_login,
        'form_registro': form_registro,
        'pestana_activa': pestana_activa
    })


@login_required
def mapa_principal(request):
    return render(request, 'mapa.html')


@login_required
def calcular_ruta(request):
    # Mockup 03: Búsqueda y selección de rutas seguras (HU-03)
    destino = request.GET.get('destino', 'Plaza Ñuñoa')
    perfil = request.GET.get('perfil', 'seguro')

    datos_perfil = {
        'seguro': {'indice': '0.87', 'distancia': '8.4 km', 'tiempo': '28 min'},
        'rapido': {'indice': '0.62', 'distancia': '7.1 km', 'tiempo': '21 min'},
        'balanced': {'indice': '0.79', 'distancia': '7.8 km', 'tiempo': '25 min'},
    }.get(perfil, {'indice': '0.87', 'distancia': '8.4 km', 'tiempo': '28 min'})

    return render(request, 'rutas.html', {
        'destino': destino,
        'perfil': perfil,
        'datos': datos_perfil
    })


@login_required
def tracking_activo(request):
    # Mockup 04 y 05: Seguimiento GPS y Cadencia (HU-04 / HU-05)
    if request.method == 'POST':
        dist = float(request.POST.get('distancia_km', 0.5))
        segs = int(request.POST.get('duracion_segundos', 60))
        mins = max(1, round(segs / 60))
        vel = round(dist / (segs / 3600), 1) if segs > 0 else 19.5
        destino = request.POST.get('destino', 'Recorrido Urbano Seguro')

        Recorrido.objects.create(
            usuario=request.user,
            titulo=f"Ruta hacia {destino}" if destino != "Recorrido Libre" else "Recorrido Urbano Seguro",
            distancia_km=dist,
            duracion_min=mins,
            velocidad_media=vel,
            cadencia_promedio=int(request.POST.get('cadencia_promedio', 84)),
            indice_seguridad=0.92,
            estado_sincronizacion='sincronizado'
        )
        return redirect('historial')

    return render(request, 'tracking.html')


@login_required
def historial_recorridos(request):
    # Mockup 06: Historial de recorridos (HU-06)
    recorridos = Recorrido.objects.filter(usuario=request.user)
    return render(request, 'historial.html', {'recorridos': recorridos})


@login_required
def panel_administrador(request):
    # Mockup 07: Control de acceso RBAC (HU-07 / CU-07 y CU-08)
    if request.user.rol != 'admin_rutas':
        return HttpResponseForbidden("HTTP 403: Acceso denegado. Se requiere rol de Administrador de Rutas.")

    # Si no hay registros aún en SQLite3, creamos los del Mockup 07 automáticamente
    if not RutaOficial.objects.exists():
        RutaOficial.objects.create(
            nombre='Ruta Segura Santiago Centro',
            distancia_km=8.4,
            nivel_seguridad=0.91,
            propuesto_por='ciclistaUrbano01',
            estado='en_revision'
        )
        RutaOficial.objects.create(
            nombre='Conexión Providencia',
            distancia_km=5.2,
            nivel_seguridad=0.89,
            propuesto_por='ciclistaUrbano01',
            estado='aprobada'
        )

    if not PuntoRiesgo.objects.exists():
        PuntoRiesgo.objects.create(
            titulo='Ciclovía Obstruida (Av. Pajaritos)',
            tipo_incidente='Construcción',
            ubicacion='Av. Pajaritos, Maipú',
            estado='pendiente'
        )

    # Procesar botones Validar / Rechazar
    if request.method == 'POST':
        tipo_item = request.POST.get('tipo_item')
        item_id = request.POST.get('item_id')
        nuevo_estado = request.POST.get('nuevo_estado')

        if tipo_item == 'ruta':
            ruta = get_object_or_404(RutaOficial, id=item_id)
            ruta.estado = nuevo_estado
            ruta.save()
        elif tipo_item == 'incidente':
            incidente = get_object_or_404(PuntoRiesgo, id=item_id)
            incidente.estado = nuevo_estado
            incidente.save()

        return redirect('panel_admin')

    rutas = RutaOficial.objects.all().order_by('-fecha_propuesta')
    incidentes = PuntoRiesgo.objects.all().order_by('-fecha_reporte')

    return render(request, 'panel_admin.html', {
        'rutas': rutas,
        'incidentes': incidentes
    })


def cerrar_sesion(request):
    logout(request)
    return redirect('login')
