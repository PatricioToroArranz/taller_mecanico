from django.urls import path
from . import views

# Configuración de rutas de la aplicación
urlpatterns = [
    path('', views.inicio, name='inicio'),  # Página de inicio
    path('listado/', views.listado_reservas, name='listado_reservas'),  # Ver todas las reservas
    path('crear/', views.crear_reserva, name='crear_reserva'),  # Crear nueva reserva
    path('eliminar/<int:id>/', views.eliminar_reserva, name='eliminar_reserva'),  # Eliminar reserva
]