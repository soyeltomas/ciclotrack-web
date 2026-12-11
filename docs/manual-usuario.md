Manual de Usuario — CicloTrack Mobile Web



Bienvenido a **CicloTrack**, tu asistente web móvil para planificar rutas seguras en bicicleta, registrar tus recorridos y colaborar con la comunidad ciclista.



---



## 1. Registro e Inicio de Sesión (`/`)



1. Ingresa a la plataforma: [https://soyeltomas123.pythonanywhere.com/](https://soyeltomas123.pythonanywhere.com/).

2. **Si eres usuario nuevo:**

   * Selecciona la pestaña **Registro**.

   * Completa tu **Nombre de usuario**, **Correo electrónico** y **Contraseña**.

   * Pulsa el botón de registro; el sistema creará tu perfil de `Ciclista` e ingresará automáticamente al mapa.

3. **Si ya tienes cuenta:**

   * En la pestaña **Iniciar Sesión**, ingresa tu correo electrónico y contraseña.

   * *Nota de seguridad:* Por protección de tu cuenta, si ingresas una contraseña incorrecta 5 veces seguidas, el acceso se bloqueará temporalmente por 15 minutos.



---



## 2. Exploración del Mapa y Planificación de Rutas (`/mapa/` y `/rutas/`)



1. Al iniciar sesión entrarás al **Mapa Principal (`/mapa/`)**, centrado en tu ubicación.

2. Escribe tu destino en el buscador superior o selecciona una ruta sugerida para pasar al **Planificador de Rutas (`/rutas/`)**.

3. En la pantalla de planificación podrás comparar **3 perfiles de viaje**:

   * **Ruta Segura (`seguro`):** Prioriza ciclovías e iluminación (Índice de seguridad `0.87`, `8.4 km`, `28 min`).

   * **Ruta Balanceada (`balanced`):** Equilibrio entre tiempo y seguridad vial (Índice `0.79`, `7.8 km`, `25 min`).

   * **Ruta Rápida (`rapido`):** Trayecto más directo (Índice `0.62`, `7.1 km`, `21 min`).

4. Pulsa **Iniciar Recorrido** para comenzar el seguimiento en vivo.



---



## 3. Grabación de Recorrido en Tiempo Real (`/tracking/`)



En la pantalla de **Tracking Activo** visualizarás:

* **Mapa en vivo** con el trazado de tu ruta en tiempo real.

* **Indicadores de rendimiento:** Distancia recorrida (`km`), tiempo transcurrido (`min:seg`), velocidad media (`km/h`) y cadencia de pedaleo (`RPM`).



### Modos de uso:

* **Modo GPS Real:** Utiliza el sensor GPS y acelerómetro de tu teléfono mientras pedaleas.

* **Modo Demo (Simulación):** Pulsa el botón **Demo** para simular un trayecto real por calles de la ciudad y probar el avance automático de métricas.

* **Guardar recorrido:** Al finalizar, pulsa el botón rojo **DETENER Y GUARDAR RECORRIDO**. Tus datos quedarán almacenados automáticamente en tu cuenta.



---



## 4. Consulta de Historial Personal (`/historial/`)



1. Accede desde la barra de navegación inferior a **Historial**.

2. Verás el listado cronológico de todos tus recorridos guardados (del más reciente al más antiguo), incluyendo:

   * Título o destino del trayecto.

   * Fecha y hora de realización.

   * Distancia total (`km`), duración (`min`) y cadencia promedio (`RPM`).

   * Estado de sincronización con la nube (`Sincronizado`).



---



## 5. Panel de Administración de Rutas (`/panel-admin/`)



*Exclusivo para usuarios con rol **Administrador de Rutas (`admin_rutas`)**.*



1. Ingresa a `/panel-admin/` desde tu cuenta autorizada.

2. **Gestión de Rutas Oficiales:** Revisa las rutas propuestas y pulsa **Aprobar** o **Rechazar** para actualizar su estado en el mapa público.

3. **Moderación de Puntos de Riesgo:** Revisa incidentes reportados por ciclistas (ej. *Ciclovía obstruida*, *Bache peligroso*) y márcalos como **Validado** o **Rechazado**.



---



## 6. Cierre de Sesión (`/logout/`)



Para salir de forma segura, especialmente si usas un dispositivo compartido, pulsa el botón **Salir** en la barra superior. Tu sesión se cerrará de inmediato.