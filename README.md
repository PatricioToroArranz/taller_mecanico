# Sistema de Gestión de Reservas - Taller Mecánico

Aplicación web desarrollada con Django para gestionar reservas de un taller mecánico.



## Características

- Crear reservas de clientes.
- Listar todas las reservas.
- Eliminar reservas.
- Diseño temático de taller mecánico.
- Interfaz responsive y moderna.



## Tecnologías Utilizadas

- Python 3.x
- Django 5.x
- SQLite
- HTML5 / CSS3



## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/PatricioToroArranz/taller_mecanico.git
cd taller_mecanico
```

### 2. Crear entorno virtual

```bash
python -m venv venv
```

#### Activar entorno virtual

- **Windows:**
  ```bash
  venv\Scripts\activate
  ```
- **Linux/macOS:**
  ```bash
  source venv/bin/activate
  ```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Aplicar migraciones

```bash
python manage.py migrate
```

### 5. Ejecutar el servidor

```bash
python manage.py runserver
```



## Estructura del Proyecto

```
taller_mecanico/
├── config/              # Configuración global del proyecto Django
│   ├── settings.py      # Configuración principal
│   ├── urls.py          # Rutas principales
│   ├── wsgi.py          # Configuración WSGI
│   └── asgi.py          # Configuración ASGI
├── reservas/            # Aplicación principal
│   ├── models.py        # Modelo de datos Reserva
│   ├── views.py         # Lógica de vistas
│   ├── urls.py          # Rutas de la app
│   ├── templates/       # Plantillas HTML
│   └── migrations/      # Migraciones de la base de datos
├── manage.py            # Script de administración
├── requirements.txt     # Dependencias del proyecto
└── README.md            # Documentación
```

## Autor

Patricio Toro Arranz

