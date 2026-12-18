from django.db import migrations, models
from django.utils.text import slugify


def completar_slugs(apps, schema_editor):
    """Les pone slug a los posts que ya existían, evitando repetidos y el nombre reservado "crear"."""
    Post = apps.get_model("posts", "Post")
    usados = set()
    for post in Post.objects.order_by("id"):
        base = slugify(post.titulo) or "post"
        slug = base
        numero = 2
        while slug == "crear" or slug in usados:
            slug = f"{base}-{numero}"
            numero += 1
        usados.add(slug)
        post.slug = slug
        post.save(update_fields=["slug"])


class Migration(migrations.Migration):

    dependencies = [
        ("posts", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="post",
            name="imagen",
            field=models.ImageField(blank=True, null=True, upload_to="posts/"),
        ),
        # Primero el slug sin "unique" (los posts viejos no tienen), después se completa y recién ahí se exige único
        migrations.AddField(
            model_name="post",
            name="slug",
            field=models.SlugField(blank=True, max_length=220, null=True),
        ),
        migrations.RunPython(completar_slugs, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="post",
            name="slug",
            field=models.SlugField(blank=True, max_length=220, unique=True),
        ),
    ]
