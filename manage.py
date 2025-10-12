#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os           # Importa el módulo OS para interactuar con el sistema operativo.
import sys          # Importa el módulo sys para acceder a argumentos y funciones del sistema.


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')  
    # Establece la variable de entorno para indicar el archivo de configuración de Django.
    try:
        from django.core.management import execute_from_command_line
        # Importa la función para ejecutar comandos administrativos de Django.
    except ImportError as exc:
        # Si Django no está instalado, lanza un error explicativo.
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)
    # Ejecuta el comando recibido por línea de comandos.


if __name__ == '__main__':
    main()
    # Si el archivo se ejecuta directamente, llama a la función principal.
