# 🔄 Proceso de Gestión de Peticiones de Modificación — CicloTrack Mobile Web

* **Sistema:** CicloTrack Mobile Web (`ciclotrack_web`)
* **Versión del Documento:** 1.0
* **Responsable de Gestión de Cambios:** Equipo de Desarrollo CicloTrack
* **Fecha de Vigencia:** Diciembre 2026

---

## 1. Propósito y Alcance
Este documento establece el procedimiento formal que debe seguir el cliente o administrador de plataforma (`admin_rutas`) para solicitar modificaciones, mejoras funcionales, ajustes de interfaz o cambios sobre el alcance base entregado de **CicloTrack Mobile Web**.

---

## 2. Canales Formales de Solicitud
Toda petición de modificación debe ingresar por alguno de los siguientes canales oficiales para garantizar su trazabilidad:

1. **Sistema de Tickets (Canal Principal):** Apertura de un *Issue* en el repositorio oficial de GitHub bajo la etiqueta `change-request`.
2. **Correo Electrónico Formal:** Envío al correo de soporte técnico `soporte@ciclotrack.cl` con el asunto `[CR-CICLOTRACK] Título de la solicitud`.
3. **Formulario de Registro de Cambios:** Envío de la plantilla estándar adjunta en la Sección 7 de este documento.

> *Nota: No se procesarán solicitudes enviadas por mensajería informal o llamadas sin respaldo escrito en alguno de los canales anteriores.*

---

## 3. Flujograma del Proceso de Modificación

```
+-----------------------------------+
| 1. RECEPCIÓN DE SOLICITUD (CR)    |
| Cliente envía plantilla formal    |
+-----------------+-----------------+
                  |
                  v
+-----------------------------------+
| 2. REGISTRO Y REVISIÓN INICIAL    |
| Validación de campos (SLA: 24h)   |
+-----------------+-----------------+
                  |
                  v
+-----------------------------------+
| 3. ANÁLISIS TÉCNICO Y ESTIMACIÓN  |
| Impacto en Django/BD/UI y horas   |
+-----------------+-----------------+
                  |
                  v
         /-----------------\
        / ¿Viable y dentro  \    NO    +----------------------------+
       <   de presupuesto?   > -------> | 4B. RECHAZO DOCUMENTADO    |
        \                   /           | Notificación con motivo    |
         \-----------------/            +----------------------------+
                  | SÍ
                  v
+-----------------------------------+
| 4A. APROBACIÓN FORMAL DEL CLIENTE |
| Firma/confirmación de alcance     |
+-----------------+-----------------+
                  |
                  v
+-----------------------------------+
| 5. DESARROLLO Y PRUEBAS (QA)      |
| Rama feature/* + tests en SQLite3 |
+-----------------+-----------------+
                  |
                  v
+-----------------------------------+
| 6. DESPLIEGUE Y CIERRE EN NUBE    |
| Pull Request -> PythonAnywhere    |
+-----------------------------------+