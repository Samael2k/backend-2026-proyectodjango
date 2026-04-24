from django.shortcuts import render
from .models import Profesor


def lista_profesores(request):
    profesores = Profesor.objects.all().order_by('apellido', 'nombre')
    contexto = {
        'profesores': profesores,
        'cantidad_profesores': profesores.count(),
    }
    return render(request, 'profesor/lista_profesores.html', contexto)
