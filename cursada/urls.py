from django.urls import path
from . import views

urlpatterns = [
    path('cursadas/', views.lista_cursadas, name='lista_cursadas'),
]
