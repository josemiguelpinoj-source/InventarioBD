from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from rest_framework import permissions, viewsets

from .models import Dato
from .serializers import DatoSerializer


# Paso 3 · La página: los datos en HTML, para personas.
# Ver es libre; escribir es trabajo del administrador (API o /admin/).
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


# Paso 5 · La API: los mismos datos en JSON, para programas.
# Ver (GET) es libre para cualquiera; escribir (POST, PUT, DELETE) es solo
# para el usuario administrador (is_staff, el mismo que entra a /admin/).
# El resto recibe 403 y en la vista navegable no aparece el formulario.
class IsAdminOrReadOnly(permissions.BasePermission):
    message = "Solo el administrador puede modificar estos datos."

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_staff)


class DatoViewSet(viewsets.ModelViewSet):
    queryset = Dato.objects.all()
    serializer_class = DatoSerializer
    permission_classes = [IsAdminOrReadOnly]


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
