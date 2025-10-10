from django.db import models

# Modelo principal: Reserva para el taller mecánico
class Reserva(models.Model):
    # Campo 1: Nombre del cliente
    nombre_cliente = models.CharField(max_length=100, verbose_name="Nombre del Cliente")
    
    # Campo 2: Descripción del servicio
    descripcion_servicio = models.TextField(verbose_name="Descripción del Servicio")
    
    # Campo 3: Fecha de la reserva (campo extra relevante)
    fecha_reserva = models.DateField(verbose_name="Fecha de Reserva")
    
    # Campo adicional para marca de vehículo
    marca_vehiculo = models.CharField(max_length=50, verbose_name="Marca del Vehículo", default="Sin especificar")
    
    # Fecha de creación automática
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Reserva"
        verbose_name_plural = "Reservas"
        ordering = ['-fecha_reserva']  # Ordenar por fecha descendente
    
    def __str__(self):
        return f"{self.nombre_cliente} - {self.fecha_reserva}"