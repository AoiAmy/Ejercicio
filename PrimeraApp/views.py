from django.shortcuts import render
from django.http import HttpResponse


def display1(request):
    return HttpResponse("<h1>Hola! Esta es la primera app :D</h1>")

def mostrar_variable1(request):
    nombre = 'inacaptino'

    html = f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Ejemplo de variable</title>
    </head>
    <body>

    <h1>Hola {nombre}, ¡Bienvenido a Back end!</h1>

    <p>En este ejemplo, estamos genrando el HTML directamente desde la vista.</p>

    </body>
    </html>
    """

    return HttpResponse(html)
