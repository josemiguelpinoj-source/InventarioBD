from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .models import Dato, Producto


# R · Leer: muestra todos los datos de la tabla
# También guarda y muestra un dato propio con request.session
@login_required
def lista(request):
    visitas = request.session.get("visitas_lista", 0) + 1
    request.session["visitas_lista"] = visitas
    request.session["ultima_visita"] = timezone.localtime().strftime("%d/%m/%Y %H:%M")

    datos = Dato.objects.all()
    contexto = {
        "datos": datos,
        "total": datos.count(),
        "productos": Producto.objects.all(),
        "visitas": visitas,
        "ultima_visita": request.session["ultima_visita"],
    }
    return render(request, "InventarioBD/lista.html", contexto)


# C · Crear: muestra el formulario y, al enviarlo, guarda un dato nuevo
@login_required
def crear(request):
    if request.method == "POST":
        Dato.objects.create(
            nombre=request.POST["nombre"],
            valor=request.POST["valor"],
            stock=request.POST["stock"],
            fecha_ingreso=request.POST["fecha_ingreso"],
            activo=request.POST.get("activo") == "on",
        )
        return redirect("lista")
    return render(request, "InventarioBD/crear.html")


# U · Actualizar: muestra el formulario con el dato y, al enviarlo, guarda los cambios
@login_required
def editar(request, id):
    dato = get_object_or_404(Dato, id=id)
    if request.method == "POST":
        dato.nombre = request.POST["nombre"]
        dato.valor = request.POST["valor"]
        dato.stock = request.POST["stock"]
        dato.fecha_ingreso = request.POST["fecha_ingreso"]
        dato.activo = request.POST.get("activo") == "on"
        dato.save()
        return redirect("lista")
    return render(request, "InventarioBD/editar.html", {"dato": dato})


# D · Eliminar: pide confirmación y, al confirmar, borra el dato
@login_required
def eliminar(request, id):
    dato = get_object_or_404(Dato, id=id)
    if request.method == "POST":
        dato.delete()
        return redirect("lista")
    return render(request, "InventarioBD/eliminar.html", {"dato": dato})
