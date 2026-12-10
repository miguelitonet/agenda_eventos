from django.utils import timezone

from django.shortcuts import get_object_or_404, render, get_list_or_404
from django.http import HttpResponse

from eventos.models import Categoria, Evento
# Create your views here.

def inicio(request):
    # contexto = {
    #     "nombre": "Miguel Angel",
    #     "apellido": "Mamani Pumari",
    #     "titulo": "Próximos eventos",
    #     "subtitulo": "Lo que pasa en tu ciudad, en un solo lugar.",
    #     "motor_db": "PostgreSQL 18.3-3"
    # }
    proximos = (Evento.objects.filter(publicado=True, fecha_inicio__gte=timezone.now()).select_related("categoria")[:6])
    contexto = {
        "titulo": "Próximos eventos",
        "subtitulo": "Lo que pasa en tu ciudad, en un solo lugar",
        "eventos": proximos,
    }
    return render(request, "eventos/inicio.html", contexto)

def informacion(request):
    masinfo = {
        "nombre": "Miguel Angel",
        "apellido": "Mamani Pumari",
        "titulo": "Información de la pagina de Eventos",
        "subtitulo": "Lo que pasa en internet, se queda en la nube.",
        "motor_db": "Almacenada en PostgreSQL 18.3-3"
    }
    return render(request, "eventos/informacion.html", masinfo)

def detalle(request, pk):
    evento = get_object_or_404(
        Evento.objects.select_related("categoria"), pk=pk, publicado=True
    )
    return render(request, "eventos/detalle.html", {"evento": evento})

def categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    eventos = categoria.eventos.filter(
        publicado=True, fecha_inicio__gte=timezone.now()
    ).select_related("categoria")
    contexto = {
        "titulo": categoria.nombre,
        "subtitulo": f"Próximos eventos de la categoría {categoria.nombre}.",
        "eventos": eventos,
    }
    return render(request, "eventos/inicio.html", contexto)

def acerca(request):
    return render(request, "eventos/acerca.html")
    #return HttpResponse("Agenda de eventos. ¡La app Jala!")

def blog(request):
    datos = {
        "id": 1,
        "nombre_prod": "Teclado",
        "precio": 200
    }
    return render(request, "eventos/blog.html", datos)

def bye(request):
    return HttpResponse("Good Bye see you in Monday")