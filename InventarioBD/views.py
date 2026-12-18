from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from rest_framework import viewsets

from .models import Dato
from .serializers import DatoSerializer


# Paso 3 · La página: los datos en HTML, para personas.
# Ver es libre; crear, editar y eliminar son trabajo de la API con sesión.
def lista(request):
    datos = list(Dato.objects.all())
    return render(
        request,
        "InventarioBD/lista.html",
        {
            "datos": datos,
            "total": len(datos),
            "suma": sum(d.valor for d in datos),
            "stock_total": sum(d.stock for d in datos),
        },
    )


# Paso 5 · La API: los mismos datos en JSON, para programas
class DatoViewSet(viewsets.ModelViewSet):
    queryset = Dato.objects.all()
    serializer_class = DatoSerializer


# Paso 7 · Crear cuenta
def registro(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect("lista")
    else:
        form = UserCreationForm()
    return render(request, "InventarioBD/registro.html", {"form": form})
