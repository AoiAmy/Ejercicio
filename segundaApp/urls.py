from django.contrib import admin
from django.urls import path
from segundaApp.views import display2

urlpatterns = [
    path('admin/', admin.site.urls),
    path('saludo/', display2),
]
