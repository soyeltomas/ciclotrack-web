Protocolo de Mantenciones del Sistema — CicloTrack Mobile Web

* **Proyecto:** CicloTrack Mobile Web (`ciclotrack_web` / App `usuarios`)
* **Motor de Base de Datos:** SQLite3 (`db.sqlite3`) + ORM Django 6.1.1
* **Entorno Productivo:** PythonAnywhere (`https://soyeltomas123.pythonanywhere.com/`)
* **Versión:** 1.0 — Diciembre 2026

---

## 1. Tipos de Mantención y Tabla Comparativa

Para garantizar la continuidad operativa, seguridad de datos y evolución funcional de **CicloTrack**, se establecen cuatro categorías formales de mantención:

| Tipo de Mantención | Definición Técnica | Disparador / Frecuencia | Ejemplo Concreto en CicloTrack | Responsable Ejecución | Responsable Aprobación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Correctiva** | Diagnóstico y reparación de defectos, errores de lógica, caídas HTTP o fallos de integridad detectados en producción. | **Por incidente** (Ante error en `error.log`, reporte de usuario o falla de validación). | Corrección de `CSRF_TRUSTED_ORIGINS` para permitir guardado `POST` en `/tracking/` bajo HTTPS o ajuste de conversión de segundos a minutos. | Desarrollador Backend / Soporte Técnico | Líder Técnico / Cliente |
| **Preventiva** | Acciones programadas para evitar degradación del rendimiento, corrupción de base de datos o vulnerabilidades futuras. | **Programada** (Mensual / Trimestral). | Respaldo periódico de `db.sqlite3`, compactación con `VACUUM`, limpieza de sesiones expiradas (`clearsessions`) y auditoría de cuentas bloqueadas. | Administrador de Sistemas / DevOps | Administrador de Rutas (`admin_rutas`) |
| **Adaptativa** | Modificaciones necesarias para mantener compatibilidad ante cambios en el entorno externo, APIs de terceros o versiones de software. | **Por cambio externo** (Actualización de Python, Django, Leaflet.js o API OSRM/Nominatim). | Actualización de endpoints de ruteo OSRM, adaptación de políticas de geolocalización GPS en navegadores móviles o migración de versión de Django. | Desarrollador Full-Stack | Líder Técnico |
| **Perfectiva** | Incorporación de mejoras funcionales, optimización de consultas SQL o refinamiento de experiencia de usuario solicitadas por el cliente. | **Por solicitud (CR)** (Según flujo en `/docs/proceso-cambios.md`). | Incorporar exportación de recorridos a formato GPX, nuevos filtros por comuna en `/rutas/` o métricas de calorías quemadas en `/historial/`. | Desarrollador Full-Stack | Cliente / Administrador de Rutas |

---

## 2. Roles y Responsabilidades

* **Desarrollador Backend / Full-Stack (Ejecutor):** Implementa parches correctivos, escribe migraciones y scripts SQL, ejecuta pruebas en entorno local y despliega cambios en PythonAnywhere.
* **Administrador de Sistemas / BD (Ejecutor Preventivo):** Ejecuta respaldos de `db.sqlite3`, aplica rutinas de mantenimiento SQL (`/db/procedimientos.sql`) y revisa logs del servidor WSGI.
* **Administrador de Rutas (`admin_rutas` / Cliente - Aprobador):** Valida en producción que las mantenciones aplicadas no afecten la operación de ciclistas, aprueba cambios perfectivos y firma el cierre de mantención.

---

## 3. Procedimientos Almacenados y Rutinas SQL (`/db/procedimientos.sql`)

Dado que **CicloTrack** opera sobre **SQLite3** (motor embebido que no utiliza sintaxis `CREATE PROCEDURE` de servidores cliente-servidor), los procedimientos almacenados del sistema se implementan como **rutinas transaccionales parametrizables y vistas almacenadas (`CREATE VIEW` / bloques `BEGIN TRANSACTION ... COMMIT`)** en `/db/procedimientos.sql`, ejecutables directamente sobre `db.sqlite3`:

| Nombre de Rutina / Vista | Tipo | Parámetros / Tablas Involucradas | Uso Operativo y Frecuencia |
| :--- | :--- | :--- | :--- |
| **`sp_resumen_metricas_ciclista`** *(Vista)* | Consulta / Reporte | Lee `usuarios_usuario` + `usuarios_recorrido` (`usuario_id`, `distancia_km`, `duracion_min`, `cadencia_promedio`). | Calcula en tiempo real el total de viajes, kilómetros acumulados, minutos pedaleados y cadencia media por cada ciclista. Uso continuo / mensual. |
| **`sp_auditoria_gobernanza_mapa`** *(Vista)* | Auditoría Preventiva | Lee `usuarios_rutaoficial` y `usuarios_puntoriesgo` agrupados por `estado`. | Entrega al `admin_rutas` el conteo de rutas oficiales (`pendiente`, `aprobada`, `rechazada`) e incidentes (`pendiente`, `validado`, `rechazado`). Uso semanal. |
| **`sp_normalizar_recorridos_huerfanos`** *(Transacción)* | Mantención Correctiva | Recibe registros de `usuarios_recorrido` con `distancia_km <= 0` o `duracion_min <= 0`. | Corrige valores límite anómalos (`0.01 km` y `1 min` mínimo) y marca `estado_sincronizacion = 'sincronizado'` para evitar errores de cálculo. Uso ante incidentes. |
| **`sp_depurar_incidentes_rechazados`** *(Transacción)* | Mantención Preventiva | Filtra `usuarios_puntoriesgo` donde `estado = 'rechazado'`. | Elimina reportes de riesgo descartados por el administrador para mantener ligero el mapa público y optimizar índices. Uso trimestral. |
| **`sp_compactar_base_datos`** *(Comando Motor)* | Mantención Preventiva | Aplica sobre todo el archivo `db.sqlite3` (`PRAGMA integrity_check` + `VACUUM`). | Verifica la integridad referencial de todas las tablas y desfragmenta el archivo SQLite3 tras borrados o migraciones. Uso trimestral. |

---

## 4. Calendario de Mantención Sugerido

| Frecuencia | Actividad de Mantención | Tipo | Comando / Acción Técnica |
| :--- | :--- | :--- | :--- |
| **Semanal** | Revisión de logs HTTP (`access.log` / `error.log`) y moderación de incidentes pendientes. | Preventiva / Correctiva | Revisión en panel `/panel-admin/` y consola PythonAnywhere. |
| **Mensual** | Respaldo completo de base de datos, limpieza de sesiones Django caducadas y revisión de métricas. | Preventiva | `cp db.sqlite3 backups/db_$(date +%F).sqlite3` y `python manage.py clearsessions`. |
| **Trimestral** | Ejecución de rutinas de depuración SQL, chequeo de integridad y compactación de `db.sqlite3`. | Preventiva | `sqlite3 db.sqlite3 < db/procedimientos.sql`. |
| **Semestral / Anual** | Auditoría de seguridad, actualización de dependencias Python/Django y revisión de APIs OSRM/Leaflet. | Adaptativa / Perfectiva | `pip list --outdated`, pruebas de regresión (`/tests/plan-pruebas.md`) y despliegue controlado. |