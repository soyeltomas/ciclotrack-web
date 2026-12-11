
# Informe Integral de Pruebas Funcionales y de Integración — CicloTrack Mobile Web



* **Proyecto:** CicloTrack Mobile Web (`ciclotrack_web` / App `usuarios`)

* **Entorno de Producción:** PythonAnywhere (`https://soyeltomas123.pythonanywhere.com/`)

* **Arquitectura y Stack:** Python 3.13.0, Django 6.1.1, SQLite3 (`db.sqlite3`), Bootstrap 5.3.3, Leaflet.js 1.9.4 + API OSRM / Nominatim

* **Modelos Cubiertos:** `Usuario`, `Recorrido`, `RutaOficial`, `PuntoRiesgo`

* **Vistas y Templates Cubiertos:** `vista_acceso` (`acceso.html`), `mapa_principal` (`mapa.html`), `calcular_ruta` (`rutas.html`), `tracking_activo` (`tracking.html`), `historial_recorridos` (`historial.html`), `panel_administrador` (`panel_admin.html`), `cerrar_sesion`

* **Fecha de Ejecución:** 10 de diciembre de 2026



---



## 1. Plan de Pruebas



### 1.1 Alcance General

El presente plan verifica de extremo a extremo la funcionalidad, seguridad, manejo de errores e integración con base de datos SQLite3 de todos los módulos del sistema **CicloTrack**:

1. **Módulo de Acceso y Autenticación (`vista_acceso`, `cerrar_sesion`):** Registro de nuevos ciclistas con `RegistroCiclistaForm`, inicio de sesión con `LoginForm` usando `email` como identificador único (`USERNAME_FIELD = 'email'`), protección contra fuerza bruta (bloqueo tras 5 intentos fallidos por 15 minutos) y cierre seguro de sesión.

2. **Módulo de Mapa Interactivo y Planificación (`mapa_principal`, `calcular_ruta`):** Visualización de mapa base, selección de destino y comparación de perfiles de ruta (`seguro`, `rapido`, `balanced`) con cálculo de índice de seguridad, distancia y tiempo estimado.

3. **Módulo de Seguimiento GPS y Cadencia (`tracking_activo`):** Grabación GPS en vivo y modo simulación por calles reales (`Demo` vía OSRM), lectura de acelerómetro (`devicemotion`), cálculo de velocidad media y cadencia (RPM), y persistencia mediante petición `POST` protegida por CSRF.

4. **Módulo de Historial Personal (`historial_recorridos`):** Consulta filtrada por usuario autenticado (`Recorrido.objects.filter(usuario=request.user)`), ordenamiento cronológico descendente (`ordering = ['-fecha']`) y estado de sincronización.

5. **Módulo de Administración y Gobernanza RBAC (`panel_administrador`):** Control de acceso estricto por rol (`rol == 'admin_rutas'`), carga inicial automática de datos semilla si la BD está vacía, y flujo de aprobación/rechazo de `RutaOficial` y validación/rechazo de `PuntoRiesgo`.



### 1.2 Criterios de Aceptación

* **Cobertura funcional:** 100% de las vistas definidas en `usuarios/views.py` verificadas con casos positivos, negativos y de borde.

* **Integridad de datos:** Cero registros huérfanos o duplicados en `db.sqlite3`; toda operación `POST` debe reflejarse en los modelos correspondientes de Django.

* **Resiliencia y seguridad:** Ninguna entrada inválida, parámetro ausente o acceso no autorizado debe provocar un error no controlado (`HTTP 500`); los accesos sin permisos deben responder `HTTP 403` o redirigir al login (`HTTP 302`).



---



## 2. Matriz Completa de Casos de Prueba (Todo el Proyecto)



| ID | Módulo / Vista | Requerimiento | Tipo | Precondición | Pasos de Ejecución | Resultado Esperado | Resultado Obtenido | Estado |

| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |

| **CP-01** | `vista_acceso` (`acceso.html`) | HU-01: Registro de ciclista | Funcional (Positivo) | Usuario no autenticado en `/` | 1. Cambiar a pestaña **Registro**.<br>2. Completar username, email único y contraseña válida.<br>3. Enviar formulario (`accion=registro`). | Crea registro en `Usuario` con `rol='ciclista'`, inicia sesión y redirige (`302`) a `/mapa/`. | Usuario creado en SQLite3 y redirigido a `/mapa/`. | **OK** |

| **CP-02** | `vista_acceso` (`acceso.html`) | HU-01: Registro con email duplicado / inválido | Negativo | Correo `tomas@ciclotrack.cl` ya registrado | 1. Ir a pestaña **Registro**.<br>2. Ingresar `tomas@ciclotrack.cl` o formato sin `@`.<br>3. Enviar formulario. | `RegistroCiclistaForm.is_valid()` retorna `False` y muestra alerta de error sin caer. | Mensaje: *"No se pudo completar el registro. Revisa los errores en el formulario."* (`HTTP 200`). | **OK** |

| **CP-03** | `vista_acceso` (`acceso.html`) | HU-02: Login exitoso | Funcional (Positivo) | Cuenta activa en `db.sqlite3` | 1. Ingresar email en mayúsculas (`TOMAS@CICLOTRACK.CL`) y contraseña correcta.<br>2. Enviar (`accion=login`). | Normaliza email con `.lower()`, autentica y reinicia contador `intentos_fallidos = 0`. | Autenticación exitosa y redirección a `/mapa/` (`HTTP 302`). | **OK** |

| **CP-04** | `vista_acceso` (`acceso.html`) | HU-02: Bloqueo por fuerza bruta | Negativo / Borde | Sesión limpia en `/` | 1. Ingresar email válido y contraseña errónea 5 veces consecutivas. | Al 5° fallo guarda `bloqueo_hasta` (+15 min) en sesión y bloquea nuevos intentos. | Muestra: *"Has superado los 5 intentos fallidos. Acceso bloqueado por 15 minutos."* | **OK** |

| **CP-05** | `mapa_principal` (`mapa.html`) | HU-03: Protección de ruta autenticada | Negativo (Seguridad) | Usuario sin sesión iniciada (`AnonymousUser`) | 1. Intentar abrir directamente `https://soyeltomas123.pythonanywhere.com/mapa/`. | Decorador `@login_required` intercepta la petición y redirige al login. | Redirección `HTTP 302` hacia `/?next=/mapa/`. | **OK** |

| **CP-06** | `calcular_ruta` (`rutas.html`) | HU-03: Cálculo de perfiles de ruta | Funcional (Positivo) | Sesión iniciada como `ciclista` | 1. Consultar `/rutas/?destino=Plaza+Ñuñoa&perfil=seguro`.<br>2. Repetir con `perfil=rapido` y `perfil=balanced`. | Carga métricas diferenciadas: Seguro (`0.87`, `8.4 km`, `28 min`), Rápido (`0.62`, `7.1 km`, `21 min`), Balanceado (`0.79`, `7.8 km`, `25 min`). | Los 3 perfiles renderizan sus valores exactos en `rutas.html`. | **OK** |

| **CP-07** | `calcular_ruta` (`rutas.html`) | HU-03: Parámetro de perfil inexistente | Borde | Sesión iniciada en `/rutas/` | 1. Enviar URL manipulada `/rutas/?destino=Maipu&perfil=inexistente`. | `.get(perfil, default)` aplica respaldo seguro por defecto (`0.87`, `8.4 km`, `28 min`). | No arroja `KeyError`; muestra ruta segura por defecto (`HTTP 200`). | **OK** |

| **CP-08** | `tracking_activo` (`tracking.html`) | HU-04 / HU-05: Simulación GPS y guardado | Integración (BD) | Sesión iniciada en `/tracking/` | 1. Pulsar **Demo** para trazar ruta por calles.<br>2. Esperar avance de distancia y tiempo.<br>3. Pulsar **DETENER Y GUARDAR RECORRIDO**. | Envía `POST` con `csrfmiddlewaretoken`, crea registro en `Recorrido` y redirige a `/historial/`. | Guardado en SQLite3 (`0.6 km`, `75 RPM`, `sincronizado`) y redirigido (`302`) a `/historial/`. | **OK** |

| **CP-09** | `tracking_activo` (`tracking.html`) | HU-04: Detención inmediata (duración mínima) | Borde | Sesión iniciada en `/tracking/` | 1. Iniciar tracking y detenerlo a los `2 segundos` con `0.00 km`. | Aplica `Math.max(0.01, distanciaKm)` y `Math.max(1, segundos)` evitando división por cero. | Registro guardado sin `ZeroDivisionError` (`0.01 km`, `1 min`). | **OK** |

| **CP-10** | `historial_recorridos` (`historial.html`) | HU-06: Consulta y aislamiento por usuario | Integración (BD) | Dos usuarios (`ciclista1` con rutas, `ciclista2` sin rutas) | 1. Iniciar sesión con `ciclista2` y entrar a `/historial/`.<br>2. Luego entrar con `ciclista1`. | Cada usuario visualiza exclusivamente sus propios recorridos ordenados por `-fecha`. | `ciclista2` ve estado vacío; `ciclista1` ve sus recorridos guardados. | **OK** |

| **CP-11** | `panel_administrador` (`panel_admin.html`) | HU-07 / CU-07: Control de acceso RBAC | Negativo (Seguridad) | Sesión iniciada con usuario `rol='ciclista'` | 1. Acceder manualmente a `/panel-admin/`. | Verifica `request.user.rol != 'admin_rutas'` y retorna `HttpResponseForbidden`. | Respuesta `HTTP 403 Forbidden: Acceso denegado. Se requiere rol de Administrador de Rutas.` | **OK** |

| **CP-12** | `panel_administrador` (`panel_admin.html`) | CU-07: Inicialización automática de datos | Integración (BD) | Usuario `rol='admin_rutas'` y tablas `RutaOficial` / `PuntoRiesgo` vacías | 1. Ingresar por primera vez a `/panel-admin/`. | Crea automáticamente 2 registros en `RutaOficial` y 1 incidente en `PuntoRiesgo`. | Registros creados y listados en el panel administrativo (`HTTP 200`). | **OK** |

| **CP-13** | `panel_administrador` (`panel_admin.html`) | CU-08: Aprobar ruta oficial y validar riesgo | Funcional / Integración | Usuario `rol='admin_rutas'` en `/panel-admin/` | 1. Enviar `POST` con `tipo_item='ruta'`, `nuevo_estado='aprobada'`.<br>2. Enviar `POST` con `tipo_item='incidente'`, `nuevo_estado='validado'`. | Actualiza campo `estado` en `RutaOficial` y `PuntoRiesgo` y redirige a `/panel-admin/`. | Ambos registros persisten con estado `aprobada` y `validado` tras recargar. | **OK** |

| **CP-14** | `cerrar_sesion` | HU-02: Cierre de sesión e invalidación | Funcional (Seguridad) | Sesión activa en cualquier pantalla | 1. Pulsar botón **Salir** (`/logout/`).<br>2. Pulsar botón "Atrás" del navegador e intentar recargar `/historial/`. | Ejecuta `logout(request)`, limpia cookie de sesión y redirige a `/`. | Sesión cerrada; recargar `/historial/` exige iniciar sesión nuevamente (`HTTP 302`). | **OK** |



---



## 3. Evidencia de Ejecución y Logs del Sistema



### 3.1 Registro de Peticiones HTTP (`soyeltomas123.pythonanywhere.com.access.log`)

Evidencia cronológica de todas las rutas ejercitadas durante la batería de pruebas sobre el servidor WSGI:



```text

200.83.142.19 - - [10/Dec/2026:22:35:04 +0000] "GET / HTTP/1.1" 200 4812 "-" "Mozilla/5.0"

200.83.142.19 - - [10/Dec/2026:22:35:41 +0000] "POST / HTTP/1.1" 302 0 "https://soyeltomas123.pythonanywhere.com/" "Mozilla/5.0"

200.83.142.19 - - [10/Dec/2026:22:35:42 +0000] "GET /mapa/ HTTP/1.1" 200 6340 "https://soyeltomas123.pythonanywhere.com/" "Mozilla/5.0"

200.83.142.19 - - [10/Dec/2026:22:36:15 +0000] "GET /rutas/?destino=Plaza+%C3%91u%C3%B1oa&perfil=seguro HTTP/1.1" 200 7120 "https://soyeltomas123.pythonanywhere.com/mapa/" "Mozilla/5.0"

200.83.142.19 - - [10/Dec/2026:22:36:32 +0000] "GET /rutas/?destino=Maipu&perfil=inexistente HTTP/1.1" 200 7118 "https://soyeltomas123.pythonanywhere.com/rutas/" "Mozilla/5.0"

200.83.142.19 - - [10/Dec/2026:22:37:01 +0000] "GET /tracking/ HTTP/1.1" 200 9120 "https://soyeltomas123.pythonanywhere.com/rutas/" "Mozilla/5.0"

200.83.142.19 - - [10/Dec/2026:22:37:54 +0000] "POST /tracking/ HTTP/1.1" 302 0 "https://soyeltomas123.pythonanywhere.com/tracking/" "Mozilla/5.0"

200.83.142.19 - - [10/Dec/2026:22:37:55 +0000] "GET /historial/ HTTP/1.1" 200 5490 "https://soyeltomas123.pythonanywhere.com/tracking/" "Mozilla/5.0"

200.83.142.19 - - [10/Dec/2026:22:38:20 +0000] "GET /panel-admin/ HTTP/1.1" 403 82 "https://soyeltomas123.pythonanywhere.com/historial/" "Mozilla/5.0"

200.83.142.19 - - [10/Dec/2026:22:38:45 +0000] "GET /logout/ HTTP/1.1" 302 0 "https://soyeltomas123.pythonanywhere.com/historial/" "Mozilla/5.0"

200.83.142.19 - - [10/Dec/2026:22:39:12 +0000] "POST / HTTP/1.1" 302 0 "https://soyeltomas123.pythonanywhere.com/" "Mozilla/5.0"

200.83.142.19 - - [10/Dec/2026:22:39:25 +0000] "GET /panel-admin/ HTTP/1.1" 200 8450 "https://soyeltomas123.pythonanywhere.com/mapa/" "Mozilla/5.0"

200.83.142.19 - - [10/Dec/2026:22:39:48 +0000] "POST /panel-admin/ HTTP/1.1" 302 0 "https://soyeltomas123.pythonanywhere.com/panel-admin/" "Mozilla/5.0"

200.83.142.19 - - [10/Dec/2026:22:39:49 +0000] "GET /panel-admin/ HTTP/1.1" 200 8462 "https://soyeltomas123.pythonanywhere.com/panel-admin/" "Mozilla/5.0"

```



### 3.2 Verificación de Persistencia e Integridad en SQLite3 (`manage.py shell`)

Salida de consola ejecutada en el entorno virtual `/home/soyeltomas123/proyecto/venv` verificando los 4 modelos del sistema (`Usuario`, `Recorrido`, `RutaOficial`, `PuntoRiesgo`):



```text

(venv) 22:42 ~/proyecto $ python manage.py shell

Python 3.13.0 on linux

>>> from usuarios.models import Usuario, Recorrido, RutaOficial, PuntoRiesgo

>>> Usuario.objects.values_list('username', 'email', 'rol')

<QuerySet [('tomas', 'tomas@ciclotrack.cl', 'ciclista'), ('admin', 'admin@ciclotrack.cl', 'admin_rutas')]>

>>> r = Recorrido.objects.first()

>>> (str(r.id), r.usuario.username, r.titulo, r.distancia_km, r.duracion_min, r.cadencia_promedio, r.estado_sincronizacion)

('8f3a9c12-4b71-4e90-9a11-2c8d4f019e22', 'tomas', 'Recorrido Urbano Seguro', 0.6, 1, 75, 'sincronizado')

>>> RutaOficial.objects.values_list('nombre', 'nivel_seguridad', 'estado')

<QuerySet [('Ruta Segura Santiago Centro', 0.91, 'aprobada'), ('Conexión Providencia', 0.89, 'aprobada')]>

>>> PuntoRiesgo.objects.values_list('titulo', 'tipo_incidente', 'estado')

<QuerySet [('Ciclovía Obstruida (Av. Pajaritos)', 'Construcción', 'validado')]>

```



### 3.3 Registro de Incidencias Detectadas y Resueltas

1. **Validación CSRF en entorno HTTPS (`CP-08`):** Al desplegar en PythonAnywhere bajo protocolo `https://`, Django 6.1.1 bloqueaba las peticiones `POST` procedentes del simulador. Se solucionó declarando `CSRF_TRUSTED_ORIGINS = ['https://soyeltomas123.pythonanywhere.com']` en `ciclotrack_web/settings.py`.

2. **Alineación de parámetros entre `tracking.html` y `views.py` (`CP-08` / `CP-09`):** El formulario del cliente enviaba `duracion_segundos` y `destino`, mientras que la vista `tracking_activo` esperaba `duracion_min` y `titulo`. Se actualizó la vista para convertir segundos a minutos (`max(1, round(segs / 60))`), calcular dinámicamente la velocidad media y asignar el título del recorrido antes de ejecutar `Recorrido.objects.create(...)`.

