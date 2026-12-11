# 🚴 CicloTrack Mobile Web



Aplicación web móvil desarrollada en **Django** para ciclistas urbanos, enfocada en la planificación de rutas seguras, registro de recorridos en tiempo real con métricas de GPS y cadencia, historial personal y moderación comunitaria de puntos de riesgo.



---



## 🌐 Enlaces del Proyecto



* **Aplicación desplegada en la nube (Producción):** [https://soyeltomas123.pythonanywhere.com/](https://soyeltomas123.pythonanywhere.com/)

* **Documentación Técnica y Manuales:**

  * [Manual de Instalación y Despliegue](docs/manual-instalacion.md)

  * [Manual de Usuario](docs/manual-usuario.md)

  * [Informe de Pruebas Funcionales e Integración](docs/pruebas.md)



---



## 🛠️ Stack Tecnológico



* **Backend:** Python 3.13.0 + Django 6.1.1

* **Base de Datos:** SQLite3 (`db.sqlite3`) con ORM de Django (migraciones SQL automáticas en `usuarios/migrations/`)

* **Frontend:** HTML5, CSS3, Bootstrap 5.3.3, JavaScript (ES6+)

* **Mapas y Geolocalización:** Leaflet.js 1.9.4 + API OSRM (cálculo de rutas por calles) + Nominatim (geocodificación)

* **Sensores Móviles:** Geolocation API (`navigator.geolocation`) y DeviceMotion API (cálculo de cadencia en RPM)

* **Hosting / Cloud:** PythonAnywhere (WSGI + HTTPS)



---