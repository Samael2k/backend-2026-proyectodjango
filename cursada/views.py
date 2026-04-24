from django.shortcuts import render
from .models import Cursada


def lista_cursadas(request):
    cursadas = Cursada.objects.select_related('profesor').prefetch_related('alumnos').order_by('-fecha_inicio')
    contexto = {
        'cursadas': cursadas,
        'cantidad_cursadas': cursadas.count(),
    }
    return render(request, 'cursada/lista_cursadas.html', contexto)
