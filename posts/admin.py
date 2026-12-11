from django.contrib import admin

from .models import Post


class PostAdmin(admin.ModelAdmin):
    # Columnas que se ven en la lista de posts del admin
    list_display = ("titulo", "autor", "estado", "fecha_creacion")


admin.site.register(Post, PostAdmin)
