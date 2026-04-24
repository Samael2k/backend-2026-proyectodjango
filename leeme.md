# Sistema de Gestión de Instituto

Este proyecto fue desarrollado con Django y permite administrar información básica de un instituto.

## Módulos incluidos
- Gestión de alumnos
- Gestión de profesores
- Gestión de cursadas

## Funcionalidades principales
- Visualización de alumnos registrados
- Visualización de profesores registrados
- Visualización de cursadas con su profesor y alumnos asociados
- Administración de registros desde el panel de Django

## Tecnologías utilizadas
- Python
- Django
- SQLite
- HTML

## Cómo ejecutar el proyecto
1. Crear y activar un entorno virtual.
2. Instalar Django:
   ```bash
   pip install django
   ```
3. Posicionarse en la carpeta del proyecto.
4. Ejecutar migraciones:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
5. Iniciar el servidor:
   ```bash
   python manage.py runserver
   ```

## Rutas principales
- `/alumnos/`
- `/profesores/`
- `/cursadas/`
- `/admin/`

## Descripción general
El objetivo del sistema es centralizar la información de alumnos, profesores y cursadas en una misma aplicación web, permitiendo una administración simple y ordenada.
