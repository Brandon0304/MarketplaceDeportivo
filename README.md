# SportMarket - El Marketplace Deportivo #1

SportMarket es una plataforma web desarrollada con Django que permite a los usuarios comprar y vender equipos deportivos de manera segura y eficiente.

## Características Principales

- 🏃‍♂️ **Marketplace Deportivo**: Compra y vende equipos deportivos
- 👥 **Comunidad Activa**: Miles de deportistas conectados
- 🛡️ **Compra Segura**: Protección del comprador en todas las transacciones
- 💰 **Mejores Precios**: Encuentra ofertas increíbles
- 🚀 **Envío Rápido**: Recibe tus productos en tiempo récord
- ⭐ **Sistema de Reseñas**: Califica y reseña productos
- 🛒 **Carrito de Compras**: Gestiona tus compras fácilmente
- 🏪 **Tiendas de Vendedores**: Los vendedores pueden crear sus propias tiendas

## Tecnologías Utilizadas

- **Backend**: Django 4.2.7
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Base de Datos**: SQLite (desarrollo) / PostgreSQL (producción)
- **Imágenes**: Pillow para procesamiento de imágenes
- **Iconos**: Font Awesome 6

## Instalación y Configuración

### Prerrequisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar el repositorio**
   ```bash
   git clone <url-del-repositorio>
   cd sportmarket
   ```

2. **Crear un entorno virtual**
   ```bash
   python -m venv venv
   ```

3. **Activar el entorno virtual**
   
   En Windows:
   ```cmd
   venv\Scripts\activate
   ```
   
   En macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

4. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

5. **Configurar la base de datos**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Crear un superusuario**
   ```bash
   python manage.py createsuperuser
   ```

7. **Cargar datos de ejemplo (opcional)**
   ```bash
   python manage.py loaddata fixtures/initial_data.json
   ```

8. **Ejecutar el servidor de desarrollo**
   ```bash
   python manage.py runserver
   ```

9. **Acceder a la aplicación**
   
   Abre tu navegador y ve a: `http://127.0.0.1:8000`

## Estructura del Proyecto

```
sportmarket/
├── manage.py
├── requirements.txt
├── README.md
├── sportmarket/          # Configuración principal del proyecto
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── accounts/             # Aplicación de usuarios
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
├── marketplace/          # Aplicación principal del marketplace
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
├── templates/            # Templates HTML
│   ├── base.html
│   ├── marketplace/
│   └── accounts/
├── static/               # Archivos estáticos
│   ├── css/
│   ├── js/
│   └── images/
└── media/                # Archivos de medios (imágenes subidas)
```

## Modelos Principales

### Usuario (User)
- Modelo personalizado basado en AbstractUser
- Campos adicionales: teléfono, dirección, es_vendedor

### Tienda (Store)
- Nombre, descripción, propietario
- Logo de la tienda
- Estado activo/inactivo

### Producto (Product)
- Nombre, descripción, precio
- Categoría, tienda, condición
- Stock, estado activo, destacado

### Carrito (Cart)
- Usuario, producto, cantidad
- Fecha de agregado

### Orden (Order)
- Usuario, monto total, estado
- Dirección de envío, fechas

## Funcionalidades

### Para Compradores
- Explorar productos por categoría
- Buscar productos
- Ver detalles de productos
- Agregar productos al carrito
- Realizar compras
- Dejar reseñas
- Ver historial de órdenes

### Para Vendedores
- Crear cuenta de vendedor
- Crear tienda
- Publicar productos
- Gestionar inventario
- Ver ventas realizadas

### Para Administradores
- Panel de administración de Django
- Gestionar usuarios, productos, órdenes
- Configurar categorías
- Moderar contenido

## Configuración de Producción

Para desplegar en producción, considera:

1. **Variables de entorno**: Usa `python-decouple` para configuraciones sensibles
2. **Base de datos**: Cambia a PostgreSQL
3. **Archivos estáticos**: Configura WhiteNoise o un CDN
4. **Seguridad**: Configura HTTPS, actualiza SECRET_KEY
5. **Servidor**: Usa Gunicorn con Nginx

## Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## Contacto

- Email: info@sportmarket.com
- Teléfono: +1 (555) 123-4567

---

¡Gracias por usar SportMarket! 🏆
