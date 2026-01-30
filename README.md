## SETUP

### Crea y activa el ambiente virtual
- python -m venv venv
- venv\Scripts\activate

### Instalar dependencias
- pip install django djangorestframework pymysql

### Configurar base de datos en config/settings.py

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": "nombre",
        "USER": "usuario",
        "PASSWORD": "pw",
        "HOST": "127.0.0.1",
        "PORT": "3306",
    }
}

### Correr migraciones
- python manage.py makemigrations
- python manage.py migrate

### Correr el servidor
- python manage.py runserver

### API Endpoints
- GET /api/health/
