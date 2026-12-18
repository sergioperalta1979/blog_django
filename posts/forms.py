from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    """Formulario para crear y editar posts, armado a partir del modelo Post."""

    class Meta:
        model = Post
        fields = ["titulo", "contenido", "autor", "estado", "imagen"]
