from django.urls import path
from . import views

app_name = 'marketplace'

urlpatterns = [
    path('', views.home, name='home'),
    path('productos/', views.product_list, name='product_list'),
    path('producto/<int:product_id>/', views.product_detail, name='product_detail'),
    path('agregar-carrito/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('carrito/', views.cart, name='cart'),
    path('actualizar-carrito/<int:cart_id>/', views.update_cart, name='update_cart'),
    path('eliminar-carrito/<int:cart_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('orden/<int:order_id>/', views.order_detail, name='order_detail'),
    path('mis-ordenes/', views.my_orders, name='my_orders'),
    path('agregar-resena/<int:product_id>/', views.add_review, name='add_review'),
    path('vender/', views.sell_product, name='sell_product'),
]
