# 🔧 Sistema de Gestión de Reservas - Taller Mecánico

Aplicación web desarrollada con Django para gestionar reservas de un taller mecánico.

## 📋 Características

- ✅ Crear reservas de clientes
- ✅ Listar todas las reservas
- ✅ Eliminar reservas
- ✅ Diseño temático de taller mecánico
- ✅ Interfaz responsive y moderna

## 🛠️ Tecnologías Utilizadas

- Python 3.x
- Django 5.x
- SQLite
- HTML5/CSS3

## 📦 Instalación

### 1. Clonar el repositorio
```bash
git clone https://github.com/TU_USUARIO/taller-mecanico.git
cd taller-mecanico

### 2. crear entorno virtualpython -m venv env
python -m venv venv

# Activar en Windows:
venv\Scripts\activate

# Activar en Linux/macOS:
source venv/bin/activate

### 3. Instalar dependencias
pip install -r requirements.txt

### 4. Aplicar migraciones
python manage.py migrate

### 5. Ejecutar el servidor
python manage.py runserver

#### Estructura del Proyecto
taller_mecanico/
├── config/              # Configuración del proyecto
├── reservas/            # Aplicación principal
│   ├── models.py       # Modelo de datos
│   ├── views.py        # Lógica de vistas
│   ├── urls.py         # Rutas
│   └── templates/      # Plantillas HTML
├── manage.py
└── requirements.txt
