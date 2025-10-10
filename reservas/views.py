from django.shortcuts import render, redirect, get_object_or_404
from .models import Reserva
from django.contrib import messages

# Vista de inicio
def inicio(request):
    """
    Vista principal que muestra la página de bienvenida del taller
    """
    return render(request, 'reservas/index.html')

# Vista para listar todas las reservas
def listado_reservas(request):
    """
    Muestra todas las reservas registradas en la base de datos
    """
    reservas = Reserva.objects.all()  # Obtener todas las reservas
    return render(request, 'reservas/listado.html', {'reservas': reservas})

# Vista para crear una nueva reserva
def crear_reserva(request):
    """
    Permite crear una nueva reserva mediante formulario POST
    """
    if request.method == 'POST':
        # Obtener datos del formulario
        nombre = request.POST.get('nombre_cliente')
        descripcion = request.POST.get('descripcion_servicio')
        fecha = request.POST.get('fecha_reserva')
        marca = request.POST.get('marca_vehiculo')
        
        # Crear y guardar la reserva en la base de datos
        Reserva.objects.create(
            nombre_cliente=nombre,
            descripcion_servicio=descripcion,
            fecha_reserva=fecha,
            marca_vehiculo=marca
        )
        
        # Mensaje de éxito
        messages.success(request, '¡Reserva creada exitosamente!')
        return redirect('listado_reservas')
    
    # Si es GET, mostrar el formulario vacío
    return render(request, 'reservas/crear.html')

# Vista para eliminar una reserva
def eliminar_reserva(request, id):
    """
    Elimina una reserva específica de la base de datos
    """
    reserva = get_object_or_404(Reserva, id=id)  # Buscar la reserva o error 404
    reserva.delete()  # Eliminar de la base de datos
    messages.success(request, 'Reserva eliminada correctamente')
    return redirect('listado_reservas')