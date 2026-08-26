from django.shortcuts import render
from django.http import HttpResponse

# Crear vistas
def display2(request):
    return HttpResponse("<h1>Hola! Esta es la segunda app :D</h1>")
