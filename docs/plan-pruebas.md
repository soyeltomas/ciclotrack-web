Plan de Pruebas de Software — CicloTrack Mobile Web

* **Proyecto:** CicloTrack Mobile Web (`ciclotrack_web` / App `usuarios`)
* **Entorno de Pruebas:** PythonAnywhere (`https://soyeltomas123.pythonanywhere.com/`)
* **Stack Evaluado:** Python 3.13.0, Django 6.1.1, SQLite3 (`db.sqlite3`), Bootstrap 5.3.3, Leaflet.js 1.9.4 + OSRM
* **Versión del Plan:** 1.0
* **Fecha de Elaboración:** 10 de diciembre de 2026

---

## 1. Objetivo y Alcance
El objetivo de este plan es establecer la estrategia, alcance, entorno y diseño de casos de prueba funcionales, de seguridad e integración con base de datos para validar que **CicloTrack Mobile Web** cumple con todas las Historias de Usuario (HU) y Casos de Uso (CU) antes de su entrega final.

### Módulos Incluidos en el Alcance:
* **Módulo de Autenticación (`vista_acceso`, `cerrar_sesion`):** Registro de ciclistas, inicio de sesión por correo electrónico, bloqueo ante 5 intentos fallidos por 15 minutos e invalidación de sesión.
* **Módulo de Mapa y Planificación (`mapa_principal`, `calcular_ruta`):** Visualización de mapa y cálculo comparativo de rutas (`seguro`, `balanced`, `rapido`).
* **Módulo de Tracking GPS y Cadencia (`tracking_activo`):** Grabación GPS / simulación OSRM, cálculo de velocidad y cadencia (RPM), y almacenamiento en `db.sqlite3`.
* **Módulo de Historial Personal (`historial_recorridos`):** Consulta filtrada por usuario autenticado y ordenamiento cronológico.
* **Módulo de Administración RBAC (`panel_administrador`):** Restricción por rol `admin_rutas`, aprobación de rutas oficiales y validación de puntos de riesgo.

---

## 2. Estrategia y Tipos de Prueba
* **Pruebas Funcionales (Caja Negra):** Verificación de flujos positivos, negativos y valores límite en formularios y parámetros GET/POST.
* **Pruebas de Integración:** Validación de lectura y escritura efectiva sobre los modelos `Usuario`, `Recorrido`, `RutaOficial` y `PuntoRiesgo` en SQLite3.
* **Pruebas de Seguridad y Control de Acceso:** Comprobación de protección CSRF en HTTPS, decoradores `@login_required` y aislamiento RBAC (`HTTP 403`).

---

## 3. Criterios de Entrada y Salida
* **Criterios de Entrada:** Aplicación desplegada en PythonAnywhere, migraciones SQL aplicadas (`manage.py migrate`) y `CSRF_TRUSTED_ORIGINS` configurado.
* **Criterios de Salida (Aceptación):** 100% de los casos críticos aprobados (`OK`), 0 errores de servidor (`HTTP 500`) y evidencia documentada en `/tests/resultados.md`.

---

## 4. Diseño y Trazabilidad de Casos de Prueba

| ID | Trazabilidad (HU / CU) | Módulo / Vista | Tipo de Prueba | Precondición | Pasos de Ejecución | Resultado Esperado |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **CP-01** | HU-01: Registro de ciclista | `vista_acceso` (`/`) | Funcional (Positivo) | Usuario sin sesión activa en `/`. | 1. Seleccionar pestaña **Registro**.<br>2. Ingresar username, correo único y contraseña válida.<br>3. Enviar formulario. | Crea registro en `Usuario` con `rol='ciclista'`, inicia sesión y redirige (`302`) a `/mapa/`. |
| **CP-02** | HU-01: Validación de registro | `vista_acceso` (`/`) | Negativo | Correo `tomas@ciclotrack.cl` ya existente en BD. | 1. Ir a **Registro**.<br>2. Ingresar correo duplicado o formato inválido.<br>3. Enviar formulario. | Rechaza el formulario (`is_valid() == False`) y muestra mensaje de error sin caída `HTTP 500`. |
| **CP-03** | HU-02: Inicio de sesión | `vista_acceso` (`/`) | Funcional (Positivo) | Cuenta activa registrada en `db.sqlite3`. | 1. Ingresar correo en mayúsculas (`TOMAS@CICLOTRACK.CL`) y contraseña correcta.<br>2. Enviar formulario. | Normaliza correo a minúsculas, autentica y redirige a `/mapa/`. |
| **CP-04** | HU-02: Protección fuerza bruta | `vista_acceso` (`/`) | Seguridad / Borde | Sesión limpia en `/`. | 1. Ingresar correo válido y contraseña incorrecta 5 veces seguidas. | Bloquea el acceso en sesión durante 15 minutos y muestra alerta de bloqueo. |
| **CP-05** | HU-03: Protección de rutas | `mapa_principal` (`/mapa/`) | Seguridad (Negativo) | Usuario anónimo sin autenticar. | 1. Acceder directamente por URL a `/mapa/`. | Intercepta petición con `@login_required` y redirige (`302`) a `/?next=/mapa/`. |
| **CP-06** | HU-03: Perfiles de ruta | `calcular_ruta` (`/rutas/`) | Funcional (Positivo) | Sesión activa como `ciclista`. | 1. Consultar `/rutas/?destino=Plaza+Ñuñoa` con perfiles `seguro`, `rapido` y `balanced`. | Renderiza índice de seguridad, distancia y tiempo diferenciados por perfil. |
| **CP-07** | HU-03: Parámetro inválido | `calcular_ruta` (`/rutas/`) | Borde | Sesión activa en `/rutas/`. | 1. Manipular URL con `perfil=inexistente`. | Aplica perfil seguro por defecto (`0.87`, `8.4 km`, `28 min`) sin lanzar `KeyError`. |
| **CP-08** | HU-04 / HU-05: Tracking y guardado | `tracking_activo` (`/tracking/`) | Integración (BD) | Sesión activa en `/tracking/`. | 1. Ejecutar modo **Demo** por calles.<br>2. Pulsar **DETENER Y GUARDAR RECORRIDO**. | Envía `POST` con token CSRF, guarda en tabla `Recorrido` y redirige a `/historial/`. |
| **CP-09** | HU-04: Duración mínima (0 seg) | `tracking_activo` (`/tracking/`) | Borde | Sesión activa en `/tracking/`. | 1. Iniciar grabación y detener a los `2 segundos` con `0.00 km`. | Aplica valores mínimos (`0.01 km`, `1 min`) evitando `ZeroDivisionError`. |
| **CP-10** | HU-06: Historial privado | `historial_recorridos` (`/historial/`) | Integración (BD) | Dos cuentas distintas (`ciclista1` con datos, `ciclista2` vacía). | 1. Consultar `/historial/` con ambas cuentas. | Cada usuario visualiza solo sus propios recorridos ordenados por fecha descendente. |
| **CP-11** | HU-07 / CU-07: Control RBAC | `panel_administrador` (`/panel-admin/`) | Seguridad (Negativo) | Sesión iniciada con rol `ciclista`. | 1. Intentar entrar manualmente a `/panel-admin/`. | Bloquea el acceso retornando `HTTP 403 Forbidden`. |
| **CP-12** | CU-07: Carga inicial de datos | `panel_administrador` (`/panel-admin/`) | Integración (BD) | Sesión `admin_rutas` y tablas administrativas vacías. | 1. Ingresar por primera vez a `/panel-admin/`. | Inicializa automáticamente 2 rutas oficiales y 1 punto de riesgo en SQLite3. |
| **CP-13** | CU-08: Moderación de rutas/riesgos | `panel_administrador` (`/panel-admin/`) | Funcional / Integración | Sesión `admin_rutas` en `/panel-admin/`. | 1. Enviar `POST` para aprobar una `RutaOficial` y validar un `PuntoRiesgo`. | Actualiza el campo `estado` en SQLite3 y persiste tras recargar la vista. |
| **CP-14** | HU-02: Cierre de sesión | `cerrar_sesion` (`/logout/`) | Seguridad | Sesión activa en el sistema. | 1. Pulsar **Salir** y luego intentar recargar `/historial/`. | Destruye la sesión y exige autenticación nuevamente (`HTTP 302`). |