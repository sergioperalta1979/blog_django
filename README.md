# Blog Django

Proyecto base de un blog web desarrollado con Django.

## Descripción

Este repositorio contiene la estructura inicial de un proyecto Django para construir un blog.
Incluye la configuración base del proyecto (`blog_project`) y una aplicación llamada `posts`.
Está configurado en español de Argentina (`es-ar`) y con la zona horaria `America/Argentina/Buenos_Aires`.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/sergioperalta1979/blog_django.git
```

Entrar a la carpeta del proyecto:

```bash
cd blog_django
```

Crear el entorno virtual:

```bash
python -m venv venv
```

Activar el entorno virtual.

En Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source venv/bin/activate
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecutar el servidor

```bash
python manage.py runserver
```

Abrir en el navegador: http://127.0.0.1:8000/

Si el puerto 8000 está ocupado, se puede usar otro:

```bash
python manage.py runserver 8001
```

## Base de datos y migraciones

El proyecto usa SQLite. El archivo `db.sqlite3` no se sube al repositorio (está en `.gitignore`), así que hay que crearlo en cada PC aplicando las migraciones:

```bash
python manage.py migrate
```

## Panel de administración

Los posts se cargan desde el panel de administración de Django.

1. Crear un superusuario (pide nombre, email y contraseña):

```bash
python manage.py createsuperuser
```

2. Iniciar el servidor:

```bash
python manage.py runserver
```

3. Entrar a http://127.0.0.1:8000/admin/ (o al puerto que se esté usando) con el superusuario.
4. En la sección **Posts**, crear publicaciones con título, contenido, autor y estado.

Solo los posts con estado **Publicado** aparecen en el sitio. Los que están en Borrador o Archivado quedan solo en el panel.

## Páginas

| Ruta | Página |
|---|---|
| `/` | Inicio, con los últimos 3 posts publicados |
| `/posts/` | Lista de todos los posts publicados |
| `/acerca/` | Acerca de |
| `/admin/` | Panel de administración |

## Aplicaciones

- `posts`: aplicación para manejar las publicaciones del blog. Tiene el modelo `Post`, el admin, las vistas, las rutas, las plantillas (`posts/templates/posts/`) y el CSS (`posts/static/posts/css/estilos.css`).