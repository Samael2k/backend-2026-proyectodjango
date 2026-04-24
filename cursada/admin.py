from django.contrib import admin
from .models import Cursada


@admin.register(Cursada)
class CursadaAdmin(admin.ModelAdmin):
    list_display = ('fecha_inicio', 'fecha_fin', 'profesor')
    list_filter = ('fecha_inicio', 'fecha_fin', 'profesor')
    ordering = ('-fecha_inicio',)
