from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Avg
from django.core.paginator import Paginator
from .models import Product, Category, Cart, Order, OrderItem, Review
from .forms import ProductForm, ReviewForm


def home(request):
    """Vista principal del marketplace"""
    featured_products = Product.objects.filter(is_featured=True, is_active=True)[:3]
    categories = Category.objects.all()[:4]
    
    context = {
        'featured_products': featured_products,
        'categories': categories,
    }
    return render(request, 'marketplace/home.html', context)


def product_list(request):
    """Lista de productos con filtros"""
    products = Product.objects.filter(is_active=True)
    categories = Category.objects.all()
    
    # Filtros
    category_id = request.GET.get('category')
    search = request.GET.get('search')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    
    if category_id:
        products = products.filter(category_id=category_id)
    
    if search:
        products = products.filter(
            Q(name__icontains=search) | Q(description__icontains=search)
        )
    
    if min_price:
        products = products.filter(price__gte=min_price)
    
    if max_price:
        products = products.filter(price__lte=max_price)
    
    # Paginación
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)
    
    context = {
        'products': products,
        'categories': categories,
        'current_category': category_id,
        'search': search,
        'min_price': min_price,
        'max_price': max_price,
    }
    return render(request, 'marketplace/product_list.html', context)


def product_detail(request, product_id):
    """Detalle de un producto"""
    product = get_object_or_404(Product, id=product_id, is_active=True)
    reviews = Review.objects.filter(product=product)
    average_rating = reviews.aggregate(Avg('rating'))['rating__avg'] or 0
    
    # Productos relacionados
    related_products = Product.objects.filter(
        category=product.category,
        is_active=True
    ).exclude(id=product_id)[:4]
    
    # Formulario de reseña
    review_form = None
    user_review = None
    if request.user.is_authenticated:
        user_review = Review.objects.filter(product=product, user=request.user).first()
        if not user_review:
            review_form = ReviewForm()
    
    context = {
        'product': product,
        'reviews': reviews,
        'average_rating': average_rating,
        'related_products': related_products,
        'review_form': review_form,
        'user_review': user_review,
    }
    return render(request, 'marketplace/product_detail.html', context)


@login_required
def add_to_cart(request, product_id):
    """Agregar producto al carrito"""
    product = get_object_or_404(Product, id=product_id, is_active=True)
    
    if product.stock <= 0:
        messages.error(request, 'Este producto no está disponible.')
        return redirect('marketplace:product_detail', product_id=product_id)
    
    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product,
        defaults={'quantity': 1}
    )
    
    if not created:
        if cart_item.quantity < product.stock:
            cart_item.quantity += 1
            cart_item.save()
        else:
            messages.error(request, 'No hay suficiente stock disponible.')
            return redirect('marketplace:product_detail', product_id=product_id)
    
    messages.success(request, f'{product.name} agregado al carrito.')
    return redirect('marketplace:cart')


@login_required
def cart(request):
    """Vista del carrito de compras"""
    cart_items = Cart.objects.filter(user=request.user)
    total = sum(item.product.price * item.quantity for item in cart_items)
    
    # Agregar subtotal por item para el template
    for item in cart_items:
        item.subtotal = item.product.price * item.quantity
    
    context = {
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'marketplace/cart.html', context)


@login_required
def update_cart(request, cart_id):
    """Actualizar cantidad en el carrito"""
    cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)
    quantity = int(request.POST.get('quantity', 1))
    
    if quantity <= 0:
        cart_item.delete()
        messages.success(request, 'Producto eliminado del carrito.')
    elif quantity <= cart_item.product.stock:
        cart_item.quantity = quantity
        cart_item.save()
        messages.success(request, 'Carrito actualizado.')
    else:
        messages.error(request, 'No hay suficiente stock disponible.')
    
    return redirect('marketplace:cart')


@login_required
def remove_from_cart(request, cart_id):
    """Eliminar producto del carrito"""
    cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)
    cart_item.delete()
    messages.success(request, 'Producto eliminado del carrito.')
    return redirect('marketplace:cart')


@login_required
def checkout(request):
    """Proceso de checkout"""
    cart_items = Cart.objects.filter(user=request.user)
    
    if not cart_items:
        messages.error(request, 'Tu carrito está vacío.')
        return redirect('marketplace:cart')
    
    total = sum(item.product.price * item.quantity for item in cart_items)
    
    # Agregar subtotal por item para el template
    for item in cart_items:
        item.subtotal = item.product.price * item.quantity
    
    if request.method == 'POST':
        # Crear orden
        order = Order.objects.create(
            user=request.user,
            total_amount=total,
            shipping_address=request.POST.get('shipping_address', '')
        )
        
        # Crear items de la orden
        for cart_item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                quantity=cart_item.quantity,
                price=cart_item.product.price
            )
            
            # Reducir stock
            cart_item.product.stock -= cart_item.quantity
            cart_item.product.save()
        
        # Limpiar carrito
        cart_items.delete()
        
        messages.success(request, f'¡Orden #{order.id} creada exitosamente!')
        return redirect('marketplace:order_detail', order_id=order.id)
    
    context = {
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'marketplace/checkout.html', context)


@login_required
def order_detail(request, order_id):
    """Detalle de una orden"""
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'marketplace/order_detail.html', {'order': order})


@login_required
def my_orders(request):
    """Lista de órdenes del usuario"""
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'marketplace/my_orders.html', {'orders': orders})


@login_required
def add_review(request, product_id):
    """Agregar reseña a un producto"""
    product = get_object_or_404(Product, id=product_id, is_active=True)
    
    # Verificar si el usuario ya tiene una reseña
    existing_review = Review.objects.filter(product=product, user=request.user).first()
    if existing_review:
        messages.error(request, 'Ya has reseñado este producto.')
        return redirect('marketplace:product_detail', product_id=product_id)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.user = request.user
            review.save()
            messages.success(request, 'Reseña agregada exitosamente.')
            return redirect('marketplace:product_detail', product_id=product_id)
    else:
        form = ReviewForm()
    
    return render(request, 'marketplace/add_review.html', {
        'form': form,
        'product': product
    })


@login_required
def sell_product(request):
    """Vista para vender un producto"""
    if not request.user.is_seller:
        messages.error(request, 'Debes ser un vendedor para publicar productos.')
        return redirect('accounts:profile')
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            # Asignar la tienda del usuario (asumiendo que tiene una)
            store = request.user.stores.first()
            if store:
                product.store = store
                product.save()
                messages.success(request, 'Producto publicado exitosamente.')
                return redirect('marketplace:product_detail', product_id=product.id)
            else:
                messages.error(request, 'Necesitas crear una tienda primero.')
    else:
        form = ProductForm()
    
    return render(request, 'marketplace/sell_product.html', {'form': form})
