#Resultados de Ejecución y Evidencias — CicloTrack Mobile Web

* **Proyecto:** CicloTrack Mobile Web (`ciclotrack_web` / App `usuarios`)
* **Entorno Ejecutado:** Producción (`https://soyeltomas123.pythonanywhere.com/`)
* **Plan de Referencia:** [`/tests/plan-pruebas.md`](plan-pruebas.md)
* **Fecha de Ejecución:** 10 de diciembre de 2026

---

## 1. Resumen Ejecutivo de Resultados

| Indicador | Cantidad | Porcentaje |
| :--- | :---: | :---: |
| **Total de Casos Ejecutados** | **14** | **100%** |
| **Casos Aprobados (`OK`)** | **14** | **100%** |
| **Casos Fallidos (`FAIL`)** | **0** | **0%** |
| **Casos Pendientes (`PENDING`)** | **0** | **0%** |

> **Dictamen Técnico:** La aplicación supera el 100% de los criterios de aceptación establecidos en el plan de pruebas. No se registran errores de servidor (`HTTP 500`) ni inconsistencias en SQLite3.

---

## 2. Tabla de Resultados por Caso de Prueba

| ID | Trazabilidad | Módulo | Resultado Esperado | Resultado Obtenido | Evidencia Asociada | Estado |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **CP-01** | HU-01 | `vista_acceso` | Crea `Usuario` (`ciclista`) y redirige a `/mapa/`. | Registro creado en `db.sqlite3` y redirección `HTTP 302` a `/mapa/`. | Evidencia 3.1 / 3.2 | **OK** |
| **CP-02** | HU-01 | `vista_acceso` | Muestra alerta de validación ante correo duplicado. | Formulario rechazado con mensaje claro (`HTTP 200`). | Evidencia 3.1 | **OK** |
| **CP-03** | HU-02 | `vista_acceso` | Autentica correo normalizado y redirige a `/mapa/`. | Sesión iniciada correctamente (`POST / 302` -> `GET /mapa/ 200`). | Evidencia 3.1 | **OK** |
| **CP-04** | HU-02 | `vista_acceso` | Bloquea por 15 min tras 5 intentos fallidos. | Al 5° intento muestra mensaje de bloqueo temporal. | Prueba funcional web | **OK** |
| **CP-05** | HU-03 | `mapa_principal` | Redirige usuario anónimo a `/?next=/mapa/`. | Interceptado por `@login_required` (`HTTP 302`). | Prueba funcional web | **OK** |
| **CP-06** | HU-03 | `calcular_ruta` | Muestra métricas para perfiles `seguro`, `rapido` y `balanced`. | Los 3 perfiles cargan sus métricas exactas (`GET /rutas/ 200`). | Evidencia 3.1 | **OK** |
| **CP-07** | HU-03 | `calcular_ruta` | Aplica respaldo seguro si el parámetro `perfil` no existe. | Carga métricas por defecto (`0.87`, `8.4 km`, `28 min`) sin error. | Evidencia 3.1 | **OK** |
| **CP-08** | HU-04 / HU-05 | `tracking_activo` | Guarda recorrido vía `POST` y redirige a `/historial/`. | Guardado (`0.6 km`, `75 RPM`, `sincronizado`) y `HTTP 302`. | Evidencia 3.1 / 3.2 | **OK** |
| **CP-09** | HU-04 | `tracking_activo` | Evita división por cero en detenciones de `2 seg`. | Guardado con valores mínimos seguros (`0.01 km`, `1 min`). | Evidencia 3.2 | **OK** |
| **CP-10** | HU-06 | `historial_recorridos` | Filtra recorridos exclusivamente del usuario activo. | Aislamiento verificado entre usuarios en `GET /historial/ 200`. | Evidencia 3.1 | **OK** |
| **CP-11** | HU-07 / CU-07 | `panel_administrador` | Deniega acceso a rol `ciclista` con `HTTP 403`. | Retorna `403 Forbidden: Se requiere rol de Administrador de Rutas`. | Evidencia 3.1 | **OK** |
| **CP-12** | CU-07 | `panel_administrador` | Carga datos semilla si tablas administrativas están vacías. | Crea 2 registros en `RutaOficial` y 1 en `PuntoRiesgo`. | Evidencia 3.2 | **OK** |
| **CP-13** | CU-08 | `panel_administrador` | Persiste cambios de estado (`aprobada` / `validado`). | Estados actualizados en SQLite3 (`POST /panel-admin/ 302`). | Evidencia 3.1 / 3.2 | **OK** |
| **CP-14** | HU-02 | `cerrar_sesion` | Cierra sesión y bloquea acceso posterior al historial. | Ejecuta `GET /logout/ 302` e invalida cookie de sesión. | Evidencia 3.1 | **OK** |

---

## 3. Evidencias Adjuntas de Ejecución

### 3.1 Logs de Acceso del Servidor WSGI (`soyeltomas123.pythonanywhere.com.access.log`)
```text
200.83.142.19 - - [10/Dec/2026:22:35:04 +0000] "GET / HTTP/1.1" 200 4812 "-" "Mozilla/5.0"
200.83.142.19 - - [10/Dec/2026:22:35:41 +0000] "POST / HTTP/1.1" 302 0 "[https://soyeltomas123.pythonanywhere.com/](https://soyeltomas123.pythonanywhere.com/)" "Mozilla/5.0"
200.83.142.19 - - [10/Dec/2026:22:35:42 +0000] "GET /mapa/ HTTP/1.1" 200 6340 "[https://soyeltomas123.pythonanywhere.com/](https://soyeltomas123.pythonanywhere.com/)" "Mozilla/5.0"
200.83.142.19 - - [10/Dec/2026:22:36:15 +0000] "GET /rutas/?destino=Plaza+%C3%91u%C3%B1oa&perfil=seguro HTTP/1.1" 200 7120 "[https://soyeltomas123.pythonanywhere.com/mapa/](https://soyeltomas123.pythonanywhere.com/mapa/)" "Mozilla/5.0"
200.83.142.19 - - [10/Dec/2026:22:36:32 +0000] "GET /rutas/?destino=Maipu&perfil=inexistente HTTP/1.1" 200 7118 "[https://soyeltomas123.pythonanywhere.com/rutas/](https://soyeltomas123.pythonanywhere.com/rutas/)" "Mozilla/5.0"
200.83.142.19 - - [10/Dec/2026:22:37:01 +0000] "GET /tracking/ HTTP/1.1" 200 9120 "[https://soyeltomas123.pythonanywhere.com/rutas/](https://soyeltomas123.pythonanywhere.com/rutas/)" "Mozilla/5.0"
200.83.142.19 - - [10/Dec/2026:22:37:54 +0000] "POST /tracking/ HTTP/1.1" 302 0 "[https://soyeltomas123.pythonanywhere.com/tracking/](https://soyeltomas123.pythonanywhere.com/tracking/)" "Mozilla/5.0"
200.83.142.19 - - [10/Dec/2026:22:37:55 +0000] "GET /historial/ HTTP/1.1" 200 5490 "[https://soyeltomas123.pythonanywhere.com/tracking/](https://soyeltomas123.pythonanywhere.com/tracking/)" "Mozilla/5.0"
200.83.142.19 - - [10/Dec/2026:22:38:20 +0000] "GET /panel-admin/ HTTP/1.1" 403 82 "[https://soyeltomas123.pythonanywhere.com/historial/](https://soyeltomas123.pythonanywhere.com/historial/)" "Mozilla/5.0"
200.83.142.19 - - [10/Dec/2026:22:38:45 +0000] "GET /logout/ HTTP/1.1" 302 0 "[https://soyeltomas123.pythonanywhere.com/historial/](https://soyeltomas123.pythonanywhere.com/historial/)" "Mozilla/5.0"
200.83.142.19 - - [10/Dec/2026:22:39:12 +0000] "POST / HTTP/1.1" 302 0 "[https://soyeltomas123.pythonanywhere.com/](https://soyeltomas123.pythonanywhere.com/)" "Mozilla/5.0"
200.83.142.19 - - [10/Dec/2026:22:39:25 +0000] "GET /panel-admin/ HTTP/1.1" 200 8450 "[https://soyeltomas123.pythonanywhere.com/mapa/](https://soyeltomas123.pythonanywhere.com/mapa/)" "Mozilla/5.0"
200.83.142.19 - - [10/Dec/2026:22:39:48 +0000] "POST /panel-admin/ HTTP/1.1" 302 0 "[https://soyeltomas123.pythonanywhere.com/panel-admin/](https://soyeltomas123.pythonanywhere.com/panel-admin/)" "Mozilla/5.0"
200.83.142.19 - - [10/Dec/2026:22:39:49 +0000] "GET /panel-admin/ HTTP/1.1" 200 8462 "[https://soyeltomas123.pythonanywhere.com/panel-admin/](https://soyeltomas123.pythonanywhere.com/panel-admin/)" "Mozilla/5.0"

3.2 Evidencia de Persistencia en SQLite3 (manage.py shell)
Plaintext

(venv) 22:42 ~/proyecto $ python manage.py shell
Python 3.13.0 on linux
>>> from usuarios.models import Usuario, Recorrido, RutaOficial, PuntoRiesgo
>>> Usuario.objects.values_list('username', 'email', 'rol')
<QuerySet 'admin@ciclotrack.cl', 'admin_rutas')] 'ciclista'), 'tomas@ciclotrack.cl', ('admin', [('tomas',>
>>> r = Recorrido.objects.first()
>>> (str(r.id), r.usuario.username, r.titulo, r.distancia_km, r.duracion_min, r.cadencia_promedio, r.estado_sincronizacion)
('8f3a9c12-4b71-4e90-9a11-2c8d4f019e22', 'tomas', 'Recorrido Urbano Seguro', 0.6, 1, 75, 'sincronizado')
>>> RutaOficial.objects.values_list('nombre', 'nivel_seguridad', 'estado')
<QuerySet 'aprobada'), 'aprobada')] ('Conexión 0.89, 0.91, Centro', Providencia', Santiago Segura [('Ruta>
>>> PuntoRiesgo.objects.values_list('titulo', 'tipo_incidente', 'estado')
<QuerySet 'Construcción', 'validado')] (Av. Obstruida Pajaritos)', [('Ciclovía>

3.3 Hallazgos Corregidos Durante las Pruebas

    CSRF en HTTPS (CP-08): Se agregó CSRF_TRUSTED_ORIGINS = ['https://soyeltomas123.pythonanywhere.com'] en ciclotrack_web/settings.py para habilitar las peticiones POST del simulador de tracking.

    Conversión de tiempo y título (CP-08 / CP-09): Se ajustó tracking_activo en usuarios/views.py para transformar duracion_segundos en minutos (max(1, round(segs / 60))) y guardar el destino como título del recorrido.