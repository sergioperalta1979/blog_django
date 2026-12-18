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

## Operaciones CRUD de posts

Desde el sitio se pueden crear, ver, editar y borrar posts, sin entrar al panel de administración.

| Operación | Ruta | Qué hace |
|---|---|---|
| Listar | `/posts/` | Muestra los posts publicados, del más nuevo al más viejo |
| Ver detalle | `/posts/<slug>/` | Muestra título, contenido, autor, estado e imagen (si tiene) |
| Crear | `/posts/crear/` | Formulario para un post nuevo, con imagen opcional |
| Editar | `/posts/<slug>/editar/` | Formulario con los datos actuales; permite cambiar la imagen |
| Eliminar | `/posts/<slug>/eliminar/` | Pide confirmación y recién después borra el post |

El `slug` es el nombre del post para la URL (por ejemplo `mi-primer-post`). Se genera solo a partir del título y no cambia si después se edita el título.

Otras páginas:

| Ruta | Página |
|---|---|
| `/` | Inicio, con los últimos 3 posts publicados |
| `/acerca/` | Acerca de |
| `/admin/` | Panel de administración |

Solo los posts en estado **Publicado** aparecen en el listado. Un post en Borrador o Archivado se puede abrir por su URL, pero no se lista.

## Imágenes de los posts

Cada post puede tener una imagen opcional.

- **Modelo:** `Post.imagen = models.ImageField(upload_to='posts/', null=True, blank=True)`. En la base de datos se guarda solo la ruta; el archivo queda en `media/posts/`.
- **Configuración** (`blog_project/settings.py`): `MEDIA_URL = '/media/'` y `MEDIA_ROOT = BASE_DIR / 'media'`.
- **Servir las imágenes en desarrollo** (`blog_project/urls.py`): se agrega `static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)` cuando `DEBUG` es verdadero.
- **Formulario:** `PostForm` (`posts/forms.py`) es un `ModelForm` con `titulo`, `contenido`, `autor`, `estado` e `imagen`. En `post_form.html` la etiqueta `<form>` lleva `enctype="multipart/form-data"`, y las vistas de crear y editar reciben `request.POST` y `request.FILES`.
- **Nueva dependencia:** `Pillow`, que Django necesita para trabajar con `ImageField`. Ya está en `requirements.txt`.
- **Al eliminar un post** también se borra el archivo de su imagen.
- La carpeta `media/` está en `.gitignore`: las imágenes que se suban localmente no se suben al repositorio.

### Cómo probar la carga de imágenes

1. Aplicar las migraciones: `python manage.py migrate`.
2. Iniciar el servidor: `python manage.py runserver`.
3. Entrar a `/posts/crear/`, completar los campos, elegir una imagen en **Imagen** y tocar **Crear post**.
4. Se abre el detalle del post y la imagen se ve en la página. También aparece en `/posts/`.
5. Probar **Editar** para cambiar la imagen, y **Eliminar** para ver la pantalla de confirmación.

## Aplicaciones

- `posts`: aplicación para manejar las publicaciones del blog. Tiene el modelo `Post`, el formulario `PostForm`, el admin, las vistas, las rutas, las plantillas (`posts/templates/posts/`) y el CSS (`posts/static/posts/css/estilos.css`).