from django.contrib import admin

from .models import Dato, Producto


@admin.register(Dato)
class DatoAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "valor", "stock", "fecha_ingreso", "activo")
    list_filter = ("activo", "fecha_ingreso")
    search_fields = ("nombre",)


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "categoria", "precio", "disponible", "fecha_registro")
    list_filter = ("disponible", "categoria")
    search_fields = ("nombre", "categoria")
