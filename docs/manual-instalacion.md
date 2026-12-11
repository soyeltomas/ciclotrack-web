Manual de Instalación y Despliegue — CicloTrack Mobile Web



Este documento detalla los requisitos técnicos, dependencias, estructura de base de datos SQL y pasos necesarios para instalar **CicloTrack** tanto en entorno local como en producción (PythonAnywhere).



---



## 1. Requisitos del Sistema



* **Sistema Operativo:** Windows 10/11, Linux (Ubuntu/Debian) o macOS.

* **Intérprete:** Python **3.11 o superior** (probado en Python 3.13.0).

* **Gestor de paquetes:** `pip` actualizado.

* **Control de versiones:** Git.

* **Navegador Web:** Google Chrome, Mozilla Firefox, Edge o Safari con soporte para Geolocation API.



---



## 2. Dependencias del Proyecto (`requirements.txt`)



El proyecto utiliza las siguientes librerías principales instaladas dentro del entorno virtual (`venv`):



* `Django==6.1.1` (Framework web principal, ORM, autenticación y protección CSRF)

* `asgiref` y `sqlparse` (Dependencias base del motor Django y análisis SQL)

* `tzdata` (Soporte de zonas horarias)



Instalación mediante consola:

```bash

pip install -r requirements.txt

```



---



## 3. Variables de Entorno y Configuración (`ciclotrack_web/settings.py`)



Para ejecutar el sistema en desarrollo o producción, verifica los siguientes parámetros en `ciclotrack_web/settings.py`:



| Parámetro / Variable | Valor en Desarrollo | Valor en Producción (PythonAnywhere) | Descripción |

| :--- | :--- | :--- | :--- |

| `SECRET_KEY` | Clave local de desarrollo | Clave segura de producción | Firma criptográfica de sesiones y tokens CSRF. |

| `DEBUG` | `True` | `False` | Desactiva trazas de error detalladas en producción. |

| `ALLOWED_HOSTS` | `['127.0.0.1', 'localhost']` | `['soyeltomas123.pythonanywhere.com']` | Dominios autorizados para servir la aplicación. |

| `CSRF_TRUSTED_ORIGINS` | `['http://127.0.0.1:8000']` | `['https://soyeltomas123.pythonanywhere.com']` | Orígenes HTTPS autorizados para peticiones `POST` (login, tracking, panel admin). |

| `AUTH_USER_MODEL` | `'usuarios.Usuario'` | `'usuarios.Usuario'` | Modelo personalizado de usuario autenticado por `email`. |



---



## 4. Base de Datos y Scripts SQL (`db.sqlite3`)



CicloTrack utiliza **SQLite3** gestionado mediante el ORM de Django. El esquema relacional completo (tablas `usuarios_usuario`, `usuarios_recorrido`, `usuarios_rutaoficial` y `usuarios_puntoriesgo`) se genera a partir de los archivos de migración ubicados en `usuarios/migrations/0001_initial.py`.



1. **Inspeccionar el SQL generado por Django antes de aplicar:**

   ```bash

   python manage.py sqlmigrate usuarios 0001

   ```

2. **Crear las tablas en `db.sqlite3`:**

   ```bash

   python manage.py makemigrations

   python manage.py migrate

   ```

3. **Crear un usuario Administrador de Rutas (`admin_rutas`) desde consola:**

   ```bash

   python manage.py shell -c "from usuarios.models import Usuario; u = Usuario.objects.create_user(username='admin', email='admin@ciclotrack.cl', password='Password123!'); u.rol='admin_rutas'; u.is_staff=True; u.save()"

   ```



---



## 5. Despliegue en la Nube (PythonAnywhere)



1. **Clonar repositorio y configurar entorno virtual en Bash:**

   ```bash

   git clone https://github.com/TU_USUARIO/TU_REPO.git ~/proyecto

   cd ~/proyecto

   python3.13 -m venv venv

   source venv/bin/activate

   pip install -r requirements.txt

   python manage.py migrate

   python manage.py collectstatic --noinput

   ```

2. **Configurar pestaña Web en PythonAnywhere:**

   * **Source code:** `/home/soyeltomas123/proyecto`

   * **Virtualenv:** `/home/soyeltomas123/proyecto/venv`

   * **Static files:** URL `/static/` apuntando a `/home/soyeltomas123/proyecto/staticfiles`

   * **WSGI configuration file:** Apuntar `DJANGO_SETTINGS_MODULE` a `'ciclotrack_web.settings'`.

3. Pulsar **Reload** y verificar acceso en `https://soyeltomas123.pythonanywhere.com/`.