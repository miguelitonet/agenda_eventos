from django.shortcuts import redirect, render
from django.http import Http404, HttpResponse, JsonResponse

def indice(request):
    #return HttpResponse("Laboratorios de rutas: prueba /practica/hola/Ana")
    contexto = {
        "titulo": "Próximos eventos",
        "subtitulo": "Lo que pasa en tu ciudad, en un solo lugar.",
    }
    return render(request, "eventos/inicio.html", contexto)



def hola(request, nombre):
    return HttpResponse(f"Hola, {nombre}. Bienvenido a la agenda")

def doble(request, numero):
    return HttpResponse(f"El doble de {numero} es: {numero * 2} ")

def par_o_impar(request, numero):
    if numero % 2 == 0:
        return HttpResponse(f"El número {numero} es par ")
    else:
        return HttpResponse(f"El número {numero} es impar ")