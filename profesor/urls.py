from django.urls import path
from . import views

urlpatterns = [
    path('profesores/', views.lista_profesores, name='lista_profesores'),
]
