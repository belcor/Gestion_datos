# Script de inicio para Render
# Este archivo ejecuta migraciones y comandos antes de iniciar la app

set -o errexit

pip install -r requirements.txt

# Si usas una base de datos, descomentar:
# python manage.py migrate  # Django
# alembic upgrade head      # SQLAlchemy

# Ejecutar tu aplicación
exec gunicorn --bind 0.0.0.0:$PORT --workers 4 main:app
