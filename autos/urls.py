from django.contrib import admin
from django.urls import path, include
from autos import views

urlpatterns = [
    path('', views.lista_autos, name='home'),  # "/" ahora muestra la lista
    path('agregar/', views.agregar_auto, name='agregar_auto'),
    path('autos/', views.lista_autos, name='lista_autos'),
    path('admin/', admin.site.urls),
]