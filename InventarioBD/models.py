from django.db import models


class Dato(models.Model):
    """La tabla de la evaluación: al menos 3 campos (nombre, valor, stock)."""

    nombre = models.CharField(max_length=100)
    valor = models.IntegerField()
    stock = models.IntegerField(default=0)

    def __str__(self):
        return self.nombre
