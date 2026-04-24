from django.shortcuts import render
from .models import Alumno


def lista_alumnos(request):
    alumnos = Alumno.objects.all().order_by('apellido', 'nombre')
    contexto = {
        'alumnos': alumnos,
        'cantidad_alumnos': alumnos.count(),
    }
    return render(request, 'alumno/lista_alumnos.html', contexto)
