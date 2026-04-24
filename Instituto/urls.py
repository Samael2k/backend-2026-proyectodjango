from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('alumno.urls')),
    path('', include('profesor.urls')),
    path('', include('cursada.urls')),
]
