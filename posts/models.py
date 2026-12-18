from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Post(models.Model):
    """Una publicación del blog."""

    # Opciones posibles para el estado: (valor guardado, texto que se ve)
    ESTADOS = [
        ("borrador", "Borrador"),
        ("publicado", "Publicado"),
        ("archivado", "Archivado"),
    ]

    titulo = models.CharField(max_length=200)
    # El slug es el "nombre para la URL" (ej. mi-primer-post). Se arma solo desde el título.
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    contenido = models.TextField()
    autor = models.CharField(max_length=100)
    # auto_now_add=True: Django guarda la fecha y hora al crear el post
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default="borrador")
    # Imagen opcional: se guarda en media/posts/ y en la base queda solo la ruta
    imagen = models.ImageField(upload_to="posts/", null=True, blank=True)

    def save(self, *args, **kwargs):
        # El slug se crea una sola vez; si se edita el título no cambia, para no romper los enlaces
        if not self.slug:
            self.slug = self.generar_slug()
        super().save(*args, **kwargs)

    def generar_slug(self):
        base = slugify(self.titulo) or "post"
        slug = base
        numero = 2
        # "crear" está reservado por la ruta posts/crear/; si el slug ya existe se agrega -2, -3...
        while slug == "crear" or Post.objects.filter(slug=slug).exists():
            slug = f"{base}-{numero}"
            numero += 1
        return slug

    def get_absolute_url(self):
        return reverse("detalle_post", kwargs={"slug": self.slug})

    def __str__(self):
        # Así se ve cada post en el panel de administración
        return self.titulo
