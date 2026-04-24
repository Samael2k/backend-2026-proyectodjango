from django.contrib import admin
from .models import Profesor


@admin.register(Profesor)
class ProfesorAdmin(admin.ModelAdmin):
    list_display = ('apellido', 'nombre', 'materia', 'email')
    search_fields = ('nombre', 'apellido', 'materia', 'email')
    ordering = ('apellido', 'nombre')
