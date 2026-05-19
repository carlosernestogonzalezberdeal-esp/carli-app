from django.shortcuts import render
from .models import Servicio

# Create your views here.

def Servicios(request):
    #Le decimos que guarde todos los servicios dentro de la clase servicio
    servicios = Servicio.objects.all()

    return render (request, "ServiciosApp/Servicios.html", {"servicios":servicios})
    