from django.shortcuts import redirect, render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required

from .models import Dato


# R · Leer: muestra todos los datos de la tabla (HTML tradicional)
@login_required
def lista(request):
    datos = Dato.objects.all()
    contexto = {
        "datos": datos,
        "total": datos.count(),
    }
    return render(request, "InventarioBD/lista.html", contexto)


# R · Leer: datos en formato JSON para carga dinámica
@login_required
def lista_ajax(request):
    datos = Dato.objects.all().values('id', 'nombre', 'valor', 'stock')
    return JsonResponse({'datos': list(datos), 'total': Dato.objects.count()})

# C · Crear: muestra el formulario y, al enviarlo, guarda un dato nuevo
@login_required
def crear(request):
    if request.method == "POST":
        Dato.objects.create(
            nombre=request.POST["nombre"],
            valor=request.POST["valor"],
            stock=request.POST["stock"]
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

