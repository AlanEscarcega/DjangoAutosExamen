from django.shortcuts import render, redirect
from .models import Auto

def agregar_auto(request):
    if request.method == "POST":
        marca = request.POST.get("marca")
        modelo = request.POST.get("modelo")
        año = request.POST.get("año")
        precio = request.POST.get("precio") or 0

        Auto.objects.create(
            marca=marca,
            modelo=modelo,
            año=año,
            precio=precio
        )

        return redirect("lista_autos")

    return render(request, "agregar_auto.html")


def lista_autos(request):
    autos = Auto.objects.all()
    return render(request, "lista_autos.html", {"autos": autos})