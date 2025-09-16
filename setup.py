#!/usr/bin/env python
"""
Script de configuración inicial para SportMarket
Ejecuta este script para configurar el proyecto por primera vez
"""

import os
import sys
import django
from django.core.management import execute_from_command_line

def setup_project():
    """Configura el proyecto SportMarket"""
    print("🏆 Configurando SportMarket...")
    
    # Configurar Django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sportmarket.settings')
    django.setup()
    
    try:
        # Crear migraciones
        print("📝 Creando migraciones...")
        execute_from_command_line(['manage.py', 'makemigrations'])
        
        # Aplicar migraciones
        print("🗄️ Aplicando migraciones...")
        execute_from_command_line(['manage.py', 'migrate'])
        
        # Crear superusuario
        print("👤 Creando superusuario...")
        execute_from_command_line(['manage.py', 'createsuperuser'])
        
        # Cargar datos iniciales
        print("📊 Cargando datos iniciales...")
        load_initial_data()
        
        print("✅ ¡SportMarket configurado exitosamente!")
        print("🚀 Ejecuta 'python manage.py runserver' para iniciar el servidor")
        
    except Exception as e:
        print(f"❌ Error durante la configuración: {e}")
        sys.exit(1)

def load_initial_data():
    """Carga datos iniciales como categorías"""
    from marketplace.models import Category
    
    categories = [
        {'name': 'Fútbol', 'description': 'Equipos y accesorios de fútbol', 'icon': 'fas fa-futbol'},
        {'name': 'Básquetbol', 'description': 'Equipos y accesorios de básquetbol', 'icon': 'fas fa-basketball-ball'},
        {'name': 'Tenis', 'description': 'Raquetas, pelotas y accesorios de tenis', 'icon': 'fas fa-table-tennis'},
        {'name': 'Running', 'description': 'Zapatillas y accesorios para correr', 'icon': 'fas fa-running'},
        {'name': 'Fitness', 'description': 'Equipos de gimnasio y fitness', 'icon': 'fas fa-dumbbell'},
        {'name': 'Natación', 'description': 'Equipos y accesorios de natación', 'icon': 'fas fa-swimmer'},
        {'name': 'Ciclismo', 'description': 'Bicicletas y accesorios de ciclismo', 'icon': 'fas fa-bicycle'},
        {'name': 'Outdoor', 'description': 'Equipos para actividades al aire libre', 'icon': 'fas fa-mountain'},
    ]
    
    for cat_data in categories:
        category, created = Category.objects.get_or_create(
            name=cat_data['name'],
            defaults={
                'description': cat_data['description'],
                'icon': cat_data['icon']
            }
        )
        if created:
            print(f"  ✓ Categoría creada: {category.name}")

if __name__ == '__main__':
    setup_project()
