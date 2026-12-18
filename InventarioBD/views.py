from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import JsonResponse
from django.shortcuts import redirect, render
from rest_framework import permissions, viewsets

from .models import Dato
from .serializers import DatoSerializer


# Paso 3 · La página: los datos en HTML, para personas.
<<<<<<< HEAD
# Ver es libre; escribir es trabajo del administrador (API o /admin/).
=======
@login_required
>>>>>>> ddca76e21f9fcca01ea458ed4e2ac5ebf9142ea3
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


<<<<<<< HEAD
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


=======
# R · Leer: datos en formato JSON para carga dinámica AJAX
@login_required
def lista_ajax(request):
    datos = Dato.objects.all().values("id", "nombre", "valor", "stock")
    return JsonResponse({"datos": list(datos), "total": Dato.objects.count()})


# C · Crear: muestra el formulario y, al enviarlo, guarda un dato nuevo
@login_required
def crear(request):
    if request.method == "POST":
        Dato.objects.create(
            nombre=request.POST["nombre"],
            valor=request.POST["valor"],
            stock=request.POST["stock"],
        )
        return redirect("lista")
    return render(request, "InventarioBD/crear.html")


# U · Actualizar: muestra el formulario con el dato y, al enviarlo, guarda los cambios
@login_required
def editar(request, id):
    dato = Dato.objects.get(id=id)
    if request.method == "POST":
        dato.nombre = request.POST["nombre"]
        dato.valor = request.POST["valor"]
        dato.stock = request.POST["stock"]
        dato.save()
        return redirect("lista")
    return render(request, "InventarioBD/editar.html", {"dato": dato})


# D · Eliminar: pide confirmación y, al confirmar, borra el dato
@login_required
def eliminar(request, id):
    dato = Dato.objects.get(id=id)
    if request.method == "POST":
        dato.delete()
        return redirect("lista")
    return render(request, "InventarioBD/eliminar.html", {"dato": dato})


# Paso 5 · La API: los mismos datos en JSON, para programas
>>>>>>> ddca76e21f9fcca01ea458ed4e2ac5ebf9142ea3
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