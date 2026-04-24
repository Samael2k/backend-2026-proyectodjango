from django.contrib import admin
from .models import Alumno


@admin.register(Alumno)
class AlumnoAdmin(admin.ModelAdmin):
    list_display = ('apellido', 'nombre', 'edad', 'email')
    search_fields = ('nombre', 'apellido', 'email')
    ordering = ('apellido', 'nombre')
