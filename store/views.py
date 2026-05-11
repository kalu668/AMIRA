from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.db import transaction
from .models import Category, Product, Wishlist, ProductInquiry, Cart, CartItem, Order, OrderItem


def product_list(request):
    """List all products with advanced filtering - PROTECTED: Login required"""
    from django.db.models import Q
    
    # Redirect unauthenticated users to signup with context
    if not request.user.is_authenticated:
        messages.warning(request, 'Please create an account or login to browse our collection.')
        return redirect('accounts:signup')
    
    products = Product.objects.filter(is_active=True).select_related('category')
    categories = Category.objects.filter(is_active=True)
    
    # Get filter parameters
    category_slug = request.GET.get('category')
    search = request.GET.get('search', '').strip()
    karat = request.GET.get('karat')
    gold_color = request.GET.get('gold_color')
    style = request.GET.get('style')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    min_weight = request.GET.get('min_weight')
    max_weight = request.GET.get('max_weight')
    availability = request.GET.get('availability')
    sort = request.GET.get('sort', '-created_at')
    
    # Search query (name, description, tags)
    if search:
        products = products.filter(
            Q(name__icontains=search) |
            Q(description__icontains=search) |
            Q(tags__icontains=search) |
            Q(ai_tags__icontains=search)
        )
    
    # Category filter
    if category_slug:
        products = products.filter(category__slug=category_slug)
    
    # Karat filter
    if karat:
        products = products.filter(karat=karat)
    
    # Gold color filter
    if gold_color:
        products = products.filter(gold_color=gold_color)
    
    # Style filter
    if style:
        products = products.filter(style=style)
    
    # Price range filter
    if min_price:
        try:
            products = products.filter(price__gte=float(min_price))
        except ValueError:
            pass
    
    if max_price:
        try:
            products = products.filter(price__lte=float(max_price))
        except ValueError:
            pass
    
    # Weight range filter
    if min_weight:
        try:
            products = products.filter(weight_grams__gte=float(min_weight))
        except ValueError:
            pass
    
    if max_weight:
        try:
            products = products.filter(weight_grams__lte=float(max_weight))
        except ValueError:
            pass
    
    # Availability filter
    if availability:
        products = products.filter(availability=availability)
    
    # Sorting
    sort_options = {
        'price_low': 'price',
        'price_high': '-price',
        'name': 'name',
        'newest': '-created_at',
        'popular': '-views',
        'weight_low': 'weight_grams',
        'weight_high': '-weight_grams',
    }
    
    if sort in sort_options:
        products = products.order_by(sort_options[sort])
    elif sort in ['price', '-price', 'name', '-created_at', 'weight_grams', '-views']:
        products = products.order_by(sort)
    
    # Get filter counts for display
    total_count = products.count()
    
    # Pagination
    paginator = Paginator(products, 24)
    page = request.GET.get('page', 1)
    products_page = paginator.get_page(page)
    
    # Handle AJAX requests for instant search
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        products_html = []
        for product in products_page:
            # Get the first gallery image or fallback
            image_url = '/static/images/hero-gold-jewelry.jpg'
            if product.gallery_images.exists():
                image_url = product.gallery_images.first().image.url
            elif product.image:
                image_url = f'/static/images/products/{product.image}'
            
            products_html.append({
                'id': str(product.id),
                'name': product.name,
                'slug': product.slug,
                'category': product.category.name if product.category else '',
                'karat': product.get_karat_display(),
                'gold_color': product.get_gold_color_display(),
                'weight': float(product.weight_grams),
                'price': float(product.current_price),
                'original_price': float(product.price) if product.has_discount else None,
                'discount_percent': product.discount_percent if product.has_discount else 0,
                'has_discount': product.has_discount,
                'availability': product.availability,
                'image_url': image_url,
                'has_video': bool(product.youtube_video_id),
            })
        
        return JsonResponse({
            'success': True,
            'products': products_html,
            'has_next': products_page.has_next(),
            'next_page': products_page.next_page_number() if products_page.has_next() else None,
            'total_count': total_count,
            'page': products_page.number,
            'num_pages': paginator.num_pages,
        })
    
    # Get unique values for filter dropdowns
    available_karats = Product.objects.filter(is_active=True).values_list('karat', flat=True).distinct()
    available_colors = Product.objects.filter(is_active=True).values_list('gold_color', flat=True).distinct()
    available_styles = Product.objects.filter(is_active=True).values_list('style', flat=True).distinct()
    
    # Get price and weight ranges
    from django.db.models import Min, Max
    price_range = Product.objects.filter(is_active=True).aggregate(Min('price'), Max('price'))
    weight_range = Product.objects.filter(is_active=True).aggregate(Min('weight_grams'), Max('weight_grams'))
    
    context = {
        'products': products_page,
        'categories': categories,
        'available_karats': available_karats,
        'available_colors': available_colors,
        'available_styles': available_styles,
        'price_range': price_range,
        'weight_range': weight_range,
        'total_count': total_count,
        # Current filters
        'current_category': category_slug,
        'current_search': search,
        'current_karat': karat,
        'current_gold_color': gold_color,
        'current_style': style,
        'current_min_price': min_price,
        'current_max_price': max_price,
        'current_min_weight': min_weight,
        'current_max_weight': max_weight,
        'current_availability': availability,
        'current_sort': sort,
    }
    
    return render(request, 'store/product_list.html', context)
        'search_query': search,
        'is_sale': sale,
        'total_products': paginator.count,
        'has_next': products_page.has_next(),
        'next_page': products_page.next_page_number() if products_page.has_next() else None,
    }
    return render(request, 'store/product_list.html', context)


def category_detail(request, slug):
    """Products in a specific category - PROTECTED"""
    if not request.user.is_authenticated:
        messages.warning(request, 'Please create an account or login to browse our collection.')
        return redirect('accounts:signup')
    
    category = get_object_or_404(Category, slug=slug, is_active=True)
    products = Product.objects.filter(category=category, is_active=True)
    
    # Pagination
    paginator = Paginator(products, 12)
    page = request.GET.get('page', 1)
    products = paginator.get_page(page)
    
    context = {
        'category': category,
        'products': products,
    }
    return render(request, 'store/category_detail.html', context)


def product_detail(request, slug):
    """Single product detail page - PROTECTED"""
    if not request.user.is_authenticated:
        messages.warning(request, 'Please create an account or login to view product details.')
        return redirect('accounts:signup')
    
    product = get_object_or_404(Product, slug=slug, is_active=True)
    
    # Increment views using model method
    product.increment_view()
    
    # Related products
    related_products = Product.objects.filter(
        category=product.category,
        is_active=True
    ).exclude(id=product.id)[:4]
    
    # Check if in wishlist
    in_wishlist = False
    if request.user.is_authenticated:
        in_wishlist = Wishlist.objects.filter(user=request.user, product=product).exists()
    
    context = {
        'product': product,
        'related_products': related_products,
        'in_wishlist': in_wishlist,
    }
    return render(request, 'store/product_detail.html', context)


@login_required
def wishlist_view(request):
    """View user's wishlist"""
    wishlist_items = Wishlist.objects.filter(user=request.user).select_related('product')
    return render(request, 'store/wishlist.html', {'wishlist_items': wishlist_items})


@login_required
def add_to_wishlist(request, product_id):
    """Add product to wishlist"""
    product = get_object_or_404(Product, id=product_id, is_active=True)
    wishlist, created = Wishlist.objects.get_or_create(user=request.user, product=product)
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'success': True, 'created': created})
    
    if created:
        messages.success(request, f'{product.name} added to wishlist!')
    else:
        messages.info(request, f'{product.name} is already in your wishlist.')
    
    return redirect('shop:product_detail', slug=product.slug)


@login_required
def remove_from_wishlist(request, product_id):
    """Remove product from wishlist"""
    product = get_object_or_404(Product, id=product_id)
    Wishlist.objects.filter(user=request.user, product=product).delete()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'success': True})
    
    messages.success(request, f'{product.name} removed from wishlist.')
    return redirect('shop:wishlist')


def product_inquiry(request, product_id):
    """Submit inquiry about a product"""
    product = get_object_or_404(Product, id=product_id, is_active=True)
    
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        message = request.POST.get('message', '').strip()
        
        if not all([name, email, phone, message]):
            messages.error(request, 'Please fill in all fields.')
            return redirect('shop:product_detail', slug=product.slug)
        
        inquiry = ProductInquiry.objects.create(
            product=product,
            user=request.user if request.user.is_authenticated else None,
            name=name,
            email=email,
            phone=phone,
            message=message
        )
        
        messages.success(request, 'Your inquiry has been submitted! We will contact you soon.')
        return redirect('shop:product_detail', slug=product.slug)
    
    return redirect('shop:product_detail', slug=product.slug)


def get_or_create_cart(user):
    """Helper to get or create user cart"""
    cart, created = Cart.objects.get_or_create(user=user)
    return cart


@login_required
def cart_view(request):
    """View shopping cart"""
    cart = get_or_create_cart(request.user)
    return render(request, 'store/cart.html', {'cart': cart})


@login_required
def add_to_cart(request, product_id):
    """Add product to cart"""
    product = get_object_or_404(Product, id=product_id, is_active=True)
    cart = get_or_create_cart(request.user)
    
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': 1}
    )
    
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_count': cart.total_items,
            'message': f'{product.name} added to cart!'
        })
    
    messages.success(request, f'{product.name} added to cart!')
    return redirect('shop:product_detail', slug=product.slug)


@login_required
def update_cart_item(request, item_id):
    """Update cart item quantity"""
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'increase':
            cart_item.quantity += 1
            cart_item.save()
        elif action == 'decrease':
            if cart_item.quantity > 1:
                cart_item.quantity -= 1
                cart_item.save()
            else:
                cart_item.delete()
                messages.success(request, 'Item removed from cart.')
                return redirect('shop:cart')
        elif action == 'remove':
            cart_item.delete()
            messages.success(request, 'Item removed from cart.')
            return redirect('shop:cart')
    
    return redirect('shop:cart')


@login_required
def remove_from_cart(request, item_id):
    """Remove item from cart"""
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    product_name = cart_item.product.name
    cart_item.delete()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        cart = get_or_create_cart(request.user)
        return JsonResponse({
            'success': True,
            'cart_count': cart.total_items,
            'cart_total': float(cart.total_price)
        })
    
    messages.success(request, f'{product_name} removed from cart.')
    return redirect('shop:cart')


@login_required
def checkout(request):
    """Checkout page with crypto payment"""
    from .crypto_payment import NOWPaymentsAPI, POPULAR_CRYPTOS
    from django.core.mail import EmailMultiAlternatives
    from django.template.loader import render_to_string
    from django.utils.html import strip_tags
    from django.conf import settings
    
    cart = get_or_create_cart(request.user)
    
    if cart.total_items == 0:
        messages.warning(request, 'Your cart is empty.')
        return redirect('shop:cart')
    
    user = request.user
    
    if request.method == 'POST':
        # Get form data
        shipping_name = request.POST.get('shipping_name', '').strip()
        shipping_phone = request.POST.get('shipping_phone', '').strip()
        shipping_email = request.POST.get('shipping_email', '').strip()
        shipping_address = request.POST.get('shipping_address', '').strip()
        shipping_city = request.POST.get('shipping_city', '').strip()
        shipping_country = request.POST.get('shipping_country', '').strip()
        pay_currency = request.POST.get('pay_currency', 'btc')
        notes = request.POST.get('notes', '').strip()
        
        # Validation
        if not all([shipping_name, shipping_phone, shipping_email, shipping_address, shipping_city, shipping_country]):
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'store/checkout.html', {'cart': cart, 'cryptos': POPULAR_CRYPTOS})
        
        with transaction.atomic():
            # Create order
            order = Order.objects.create(
                user=user,
                shipping_name=shipping_name,
                shipping_phone=shipping_phone,
                shipping_email=shipping_email,
                shipping_address=shipping_address,
                shipping_city=shipping_city,
                shipping_country=shipping_country,
                payment_method='crypto',
                notes=notes,
                subtotal=cart.total_price,
                shipping_cost=0,
                total=cart.total_price,
                payment_status='pending'
            )
            
            # Create order items
            for cart_item in cart.items.all():
                OrderItem.objects.create(
                    order=order,
                    product=cart_item.product,
                    product_name=cart_item.product.name,
                    product_karat=cart_item.product.karat,
                    product_weight=cart_item.product.weight_grams,
                    price=cart_item.product.current_price,
                    quantity=cart_item.quantity
                )
            
            # Create crypto payment
            nowpayments = NOWPaymentsAPI()
            payment = nowpayments.create_payment(
                price_amount=float(order.total),
                price_currency='usd',
                pay_currency=pay_currency,
                order_id=str(order.id),
                order_description=f'Order #{order.order_number}',
                ipn_callback_url=request.build_absolute_uri('/payments/nowpayments/callback/'),
                success_url=request.build_absolute_uri(f'/orders/{order.id}/'),
                cancel_url=request.build_absolute_uri('/checkout/')
            )
            
            if payment:
                # Store payment info
                order.payment_id = payment.get('payment_id')
                order.save()
                
                # Send confirmation emails
                try:
                    # Customer email
                    subject = f'Order Confirmation - #{order.order_number}'
                    html = render_to_string('emails/order_confirmation.html', {'order': order, 'company_name': settings.COMPANY_NAME, 'website': settings.COMPANY_WEBSITE})
                    email = EmailMultiAlternatives(subject, strip_tags(html), settings.DEFAULT_FROM_EMAIL, [order.shipping_email])
                    email.attach_alternative(html, "text/html")
                    email.send(fail_silently=True)
                    
                    # Admin email
                    admin_subject = f'New Order #{order.order_number}'
                    admin_html = render_to_string('emails/admin_new_order.html', {'order': order, 'company_name': settings.COMPANY_NAME, 'website': settings.COMPANY_WEBSITE})
                    admin_email = EmailMultiAlternatives(admin_subject, strip_tags(admin_html), settings.DEFAULT_FROM_EMAIL, [settings.COMPANY_EMAIL])
                    admin_email.attach_alternative(admin_html, "text/html")
                    admin_email.send(fail_silently=True)
                except Exception as e:
                    print(f"Email error: {e}")
                
                # Clear cart
                cart.items.all().delete()
                
                # Redirect to NOWPayments
                return redirect(payment.get('invoice_url'))
            else:
                messages.error(request, 'Payment gateway error. Please try again.')
                return render(request, 'store/checkout.html', {'cart': cart, 'cryptos': POPULAR_CRYPTOS})
    
    context = {
        'cart': cart,
        'user': user,
        'cryptos': POPULAR_CRYPTOS
    }
    return render(request, 'store/checkout.html', context)


@login_required
def order_history(request):
    """View order history"""
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'store/order_history.html', {'orders': orders})


@login_required
def order_detail(request, order_id):
    """View order details"""
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'store/order_detail.html', {'order': order})


def cart_count(request):
    """API to get cart count (for navbar)"""
    if request.user.is_authenticated:
        cart = get_or_create_cart(request.user)
        return JsonResponse({'count': cart.total_items})
    return JsonResponse({'count': 0})



@login_required
def payment_details(request):
    """Payment details page showing total amount and crypto payment instructions"""
    cart, created = Cart.objects.get_or_create(user=request.user)
    
    if cart.total_items == 0:
        messages.info(request, 'Your cart is empty. Add items before proceeding to payment.')
        return redirect('shop:product_list')
    
    return render(request, 'store/payment_details.html', {'cart': cart})