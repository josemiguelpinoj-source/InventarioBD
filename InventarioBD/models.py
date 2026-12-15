from django.db import models
from django.utils import timezone


class Dato(models.Model):
    """Tabla principal: repuestos de un inventario."""
    nombre = models.CharField(max_length=100)          # texto
    valor = models.IntegerField()                     # número entero
    stock = models.IntegerField()                     # número entero
    fecha_ingreso = models.DateField(                 # fecha
        default=timezone.localdate
    )
    activo = models.BooleanField(default=True)        # verdadero/falso

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    """Tabla propia2: categorías de productos del inventario."""
    nombre = models.CharField(max_length=100)          # texto
    categoria = models.CharField(max_length=50)        # texto
    precio = models.DecimalField(                     # número decimal
        max_digits=10, decimal_places=0
    )
    disponible = models.BooleanField(default=True)     # verdadero/falso
    fecha_registro = models.DateField(                # fecha
        default=timezone.localdate
    )

    def __str__(self):
        return f"{self.nombre} ({self.categoria})"
