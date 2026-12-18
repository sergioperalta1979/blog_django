from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm
from .models import Post


def inicio(request):
    """Muestra la página de inicio con los últimos posts publicados."""
    posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")[:3]
    context = {"posts": posts}
    return render(request, "posts/inicio.html", context)


def lista_posts(request):
    """Muestra todos los posts publicados, del más nuevo al más viejo."""
    posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")
    context = {"posts": posts}
    return render(request, "posts/lista_posts.html", context)


def detalle_post(request, slug):
    """Muestra un post completo, con su imagen si tiene."""
    post = get_object_or_404(Post, slug=slug)
    return render(request, "posts/detalle_post.html", {"post": post})


def crear_post(request):
    """Muestra el formulario vacío (GET) o guarda un post nuevo (POST)."""
    if request.method == "POST":
        # request.FILES lleva la imagen subida; sin esto el archivo no se guarda
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save()
            return redirect("detalle_post", slug=post.slug)
    else:
        # Al crear desde el sitio, el estado arranca en "publicado" para que el post aparezca en el listado
        form = PostForm(initial={"estado": "publicado"})
    context = {"form": form, "titulo_pagina": "Nuevo post", "texto_boton": "Crear post"}
    return render(request, "posts/post_form.html", context)


def editar_post(request, slug):
    """Muestra el formulario con los datos del post (GET) o guarda los cambios (POST)."""
    post = get_object_or_404(Post, slug=slug)
    if request.method == "POST":
        # instance=post le dice a Django que edite este post y no cree uno nuevo
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            post = form.save()
            return redirect("detalle_post", slug=post.slug)
    else:
        form = PostForm(instance=post)
    context = {"form": form, "post": post, "titulo_pagina": "Editar post", "texto_boton": "Guardar cambios"}
    return render(request, "posts/post_form.html", context)


def eliminar_post(request, slug):
    """Pide confirmación (GET) y recién después borra el post (POST)."""
    post = get_object_or_404(Post, slug=slug)
    if request.method == "POST":
        # .delete() borra la fila pero no el archivo de la imagen: se borra aparte para no dejarlo huérfano
        if post.imagen:
            post.imagen.delete(save=False)
        post.delete()
        return redirect("lista_posts")
    return render(request, "posts/post_confirm_delete.html", {"post": post})


def acerca(request):
    """Muestra la página "Acerca de"."""
    return render(request, "posts/acerca.html")
