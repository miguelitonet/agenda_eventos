from django.urls import path
from . import views_practica as views

app_name = "practica"

urlpatterns = [
    path("", views.indice, name="indice"),
    path("hola/<str:nombre>", views.hola, name="hola"),
    path("doble/<int:numero>", views.doble, name="doble"),
    path("par_o_impar/<int:numero>", views.par_o_impar, name="par_o_impar"),
]