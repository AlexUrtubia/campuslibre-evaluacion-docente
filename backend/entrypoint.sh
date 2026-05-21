#!/bin/sh

echo "Aplicando migraciones..."
python manage.py migrate

echo "Cargando datos iniciales..."
python manage.py seed

echo "Iniciando servidor Django..."
python manage.py runserver 0.0.0.0:8000