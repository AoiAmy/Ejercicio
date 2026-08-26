from django.contrib import admin
from django.urls import path
from segundaApp.views import display2, mostrar_render

urlpatterns = [
    path('admin/', admin.site.urls),
    path('saludo/', display2),
    path('render/', mostrar_render, name='render')
]
