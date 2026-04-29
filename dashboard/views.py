from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from store.models import Product, Category, Order
from reviews.models import Review


def home(request):
    """Landing page"""
    featured_products = Product.objects.filter(is_active=True, is_featured=True)[:8]
    categories = Category.objects.filter(is_active=True)[:6]
    reviews = Review.objects.filter(is_approved=True, show_on_homepage=True)[:6]
    
    # Get videos from database (YouTube/Vimeo embeds)
    from dashboard.models import LandingPageVideo
    landing_videos = LandingPageVideo.objects.filter(is_active=True)[:12]
    
    # Build category showcase with sample products
    category_showcase = []
    for category in categories:
        sample_products = Product.objects.filter(
            category=category, 
            is_active=True
        )[:4]  # Get 4 products for 2x2 grid
        if sample_products:
            category_showcase.append({
                'category': category,
                'sample_products': sample_products
            })
    
    # Get collection products (for new curated collections section)
    wedding_products = Product.objects.filter(is_active=True, tags__icontains='wedding')[:4]
    luxury_products = Product.objects.filter(is_active=True, tags__icontains='luxury')[:4]
    sale_products = Product.objects.filter(is_active=True, discount_price__isnull=False)[:4]
    mens_products = Product.objects.filter(is_active=True, tags__icontains='mens')[:4]
    
    context = {
        'featured_products': featured_products,
        'categories': categories,
        'category_showcase': category_showcase,
        'reviews': reviews,
        'rotating_reviews': reviews,  # For rotating reviews carousel
        'landing_videos': landing_videos,  # YouTube/Vimeo videos from database
        'wedding_products': wedding_products,
        'luxury_products': luxury_products,
        'sale_products': sale_products,
        'mens_products': mens_products,
    }
    return render(request, 'home.html', context)


@login_required
def dashboard(request):
    """Enhanced user main panel - Central hub for buying gold"""
    from store.models import Cart, Wishlist
    from dashboard.models import CryptoWallet
    
    user = request.user
    
    # Get featured products for quick buying
    featured_products = Product.objects.filter(
        is_active=True, 
        is_featured=True
    ).select_related('category')[:8]
    
    # Get cart
    cart, _ = Cart.objects.get_or_create(user=user)
    
    # Get wishlist items
    wishlist_items = Wishlist.objects.filter(user=user).select_related('product')
    wishlist_count = wishlist_items.count()
    
    # Get inquiries and orders
    inquiries = user.productinquiry_set.all().order_by('-created_at')[:5]
    orders = user.orders.all().order_by('-created_at')[:5]
    order_count = user.orders.count()
    
    # Get active crypto wallets
    crypto_wallets = CryptoWallet.objects.filter(is_active=True).order_by('display_order')
    
    context = {
        'featured_products': featured_products,
        'cart': cart,
        'wishlist_items': wishlist_items,
        'wishlist_count': wishlist_count,
        'inquiries': inquiries,
        'orders': orders,
        'order_count': order_count,
        'crypto_wallets': crypto_wallets,
    }
    return render(request, 'dashboard/dashboard-revamped.html', context)


def about(request):
    """About us page"""
    return render(request, 'dashboard/about.html')


def contact(request):
    """Contact page"""
    return render(request, 'dashboard/contact.html')


def faq(request):
    """FAQ page"""
    return render(request, 'dashboard/faq.html')


def terms(request):
    """Terms of service"""
    return render(request, 'dashboard/terms.html')


def privacy(request):
    """Privacy policy"""
    return render(request, 'dashboard/privacy.html')


def partners(request):
    """Partners page - delivery, payment, and crypto partners"""
    from dashboard.models import Partner
    
    delivery_partners = Partner.objects.filter(category='delivery', is_active=True).order_by('order')
    payment_partners = Partner.objects.filter(category='payment', is_active=True).order_by('order')
    crypto_partners = Partner.objects.filter(category='crypto', is_active=True).order_by('order')
    insurance_partners = Partner.objects.filter(category='insurance', is_active=True).order_by('order')
    
    context = {
        'delivery_partners': delivery_partners,
        'payment_partners': payment_partners,
        'crypto_partners': crypto_partners,
        'insurance_partners': insurance_partners,
    }
    return render(request, 'dashboard/partners.html', context)


def stores(request):
    """Store locations page"""
    from dashboard.models import StoreLocation
    
    store_locations = StoreLocation.objects.filter(is_active=True).order_by('order')
    
    context = {
        'store_locations': store_locations,
    }
    return render(request, 'dashboard/stores.html', context)


def certificate(request):
    """Gold certificate authenticity page"""
    return render(request, 'dashboard/certificate.html')


def tiktok(request):
    """TikTok app-style page with embedded profile and videos"""
    return render(request, 'dashboard/tiktok_app.html')


def tiktok_thumbnail(request, video_id):
    """Proxy TikTok video thumbnail to avoid CORS issues"""
    import requests
    from django.http import JsonResponse
    
    try:
        url = f"https://www.tiktok.com/oembed?url=https://www.tiktok.com/@amira_aldahab/video/{video_id}"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            return JsonResponse({
                'thumbnail_url': data.get('thumbnail_url', ''),
                'title': data.get('title', '')
            })
    except Exception as e:
        pass
    
    return JsonResponse({'thumbnail_url': '', 'title': ''})


def tiktok_profile_image(request):
    """Serve TikTok profile image - proxied to avoid CDN expiration"""
    import requests
    from django.http import HttpResponse, FileResponse
    import os
    from django.conf import settings
    
    # Try to get fresh profile image from TikTok's oEmbed
    try:
        # Get a video's oEmbed which might contain author info
        url = "https://www.tiktok.com/oembed?url=https://www.tiktok.com/@amira_aldahab"
        response = requests.get(url, timeout=5, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        if response.status_code == 200:
            # Return the HTML which contains the profile embed
            pass
    except:
        pass
    
    # Fallback to local logo
    logo_path = os.path.join(settings.STATIC_ROOT or settings.STATICFILES_DIRS[0], 'images', 'amira_logo.jpg')
    if os.path.exists(logo_path):
        return FileResponse(open(logo_path, 'rb'), content_type='image/jpeg')
    
    return HttpResponse(status=404)


@login_required
def analytics(request):
    """Analytics main panel for staff members"""
    from django.contrib.auth.decorators import user_passes_test
    from django.db.models import Sum, Count, Avg, Q
    from django.db.models.functions import TruncDate
    from django.utils import timezone
    from datetime import timedelta
    
    # Check if user is staff
    if not request.user.is_staff:
        return render(request, 'dashboard/403.html', status=403)
    
    # Date range for analytics (last 30 days by default)
    days = int(request.GET.get('days', 30))
    start_date = timezone.now() - timedelta(days=days)
    
    # Order statistics
    total_orders = Order.objects.count()
    orders_period = Order.objects.filter(created_at__gte=start_date)
    orders_count = orders_period.count()
    
    # Revenue statistics
    total_revenue = orders_period.aggregate(
        total=Sum('total_amount')
    )['total'] or 0
    
    avg_order_value = orders_period.aggregate(
        avg=Avg('total_amount')
    )['avg'] or 0
    
    # Orders by status
    orders_by_status = orders_period.values('status').annotate(
        count=Count('id')
    ).order_by('-count')
    
    # Daily orders trend
    daily_orders = orders_period.annotate(
        date=TruncDate('created_at')
    ).values('date').annotate(
        count=Count('id'),
        revenue=Sum('total_amount')
    ).order_by('date')
    
    # Top selling products
    top_products = Product.objects.filter(
        order_items__order__created_at__gte=start_date
    ).annotate(
        sales_count=Count('order_items'),
        total_revenue=Sum('order_items__quantity')
    ).order_by('-sales_count')[:10]
    
    # Customer statistics
    total_customers = Order.objects.values('user').distinct().count()
    new_customers = Order.objects.filter(
        created_at__gte=start_date
    ).values('user').distinct().count()
    
    # Product statistics
    total_products = Product.objects.filter(is_active=True).count()
    low_stock_products = Product.objects.filter(
        availability='low_stock', is_active=True
    ).count()
    out_of_stock = Product.objects.filter(
        availability='out_of_stock'
    ).count()
    
    # Recent orders
    recent_orders = Order.objects.select_related('user').order_by('-created_at')[:10]
    
    context = {
        'days': days,
        'start_date': start_date,
        'total_orders': total_orders,
        'orders_count': orders_count,
        'total_revenue': total_revenue,
        'avg_order_value': avg_order_value,
        'orders_by_status': orders_by_status,
        'daily_orders': list(daily_orders),
        'top_products': top_products,
        'total_customers': total_customers,
        'new_customers': new_customers,
        'total_products': total_products,
        'low_stock_products': low_stock_products,
        'out_of_stock': out_of_stock,
        'recent_orders': recent_orders,
    }
    return render(request, 'dashboard/analytics.html', context)


@login_required
def order_management(request):
    """Order management view for staff"""
    if not request.user.is_staff:
        return render(request, 'dashboard/403.html', status=403)
    
    from django.db.models import Q
    from django.core.paginator import Paginator
    
    # Filters
    status_filter = request.GET.get('status', '')
    search_query = request.GET.get('search', '')
    
    orders = Order.objects.select_related('user').prefetch_related('items__product').order_by('-created_at')
    
    if status_filter:
        orders = orders.filter(status=status_filter)
    
    if search_query:
        orders = orders.filter(
            Q(order_number__icontains=search_query) |
            Q(user__email__icontains=search_query) |
            Q(shipping_name__icontains=search_query)
        )
    
    # Pagination
    paginator = Paginator(orders, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'orders': page_obj,
        'status_filter': status_filter,
        'search_query': search_query,
        'status_choices': Order.STATUS_CHOICES,
    }
    return render(request, 'dashboard/order_management.html', context)


@login_required
def user_profile(request):
    """User profile and settings"""
    from accounts.forms import UserProfileForm
    from django.contrib import messages
    from django.shortcuts import redirect
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('dashboard:user_profile')
    else:
        form = UserProfileForm(instance=request.user)
    
    context = {
        'form': form,
    }
    return render(request, 'dashboard/user_profile.html', context)


@login_required
def notifications_center(request):
    """User notifications center"""
    from notifications.models import Notification
    from django.core.paginator import Paginator
    
    notifications = Notification.objects.filter(user=request.user).order_by('-created_at')
    
    # Mark as read if requested
    if request.GET.get('mark_read'):
        notifications.filter(is_read=False).update(is_read=True)
    
    # Pagination
    paginator = Paginator(notifications, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'notifications': page_obj,
        'unread_count': notifications.filter(is_read=False).count(),
    }
    return render(request, 'dashboard/notifications.html', context)


@login_required
def export_data(request):
    """Export orders or products to CSV"""
    import csv
    from django.http import HttpResponse
    from datetime import datetime
    
    export_type = request.GET.get('type', 'orders')
    
    if export_type == 'orders':
        # Export orders
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="orders_{datetime.now().strftime("%Y%m%d")}.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['Order Number', 'Customer Email', 'Date', 'Total Amount', 'Status', 'Payment Method', 'Shipping Country'])
        
        orders = Order.objects.select_related('user').all()
        
        if not request.user.is_staff:
            orders = orders.filter(user=request.user)
        
        for order in orders:
            writer.writerow([
                order.order_number,
                order.user.email,
                order.created_at.strftime('%Y-%m-%d %H:%M'),
                f"{order.total_amount}",
                order.get_status_display(),
                order.get_payment_method_display(),
                order.shipping_country
            ])
        
        return response
    
    elif export_type == 'products' and request.user.is_staff:
        # Export products (staff only)
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="products_{datetime.now().strftime("%Y%m%d")}.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['Name', 'Category', 'Karat', 'Weight (g)', 'Price', 'Discount Price', 'Stock', 'Is Active', 'Views', 'Purchases'])
        
        products = Product.objects.select_related('category').all()
        
        for product in products:
            writer.writerow([
                product.name,
                product.category.name,
                product.get_karat_display(),
                product.weight_grams,
                product.price,
                product.discount_price or '',
                product.get_availability_display(),
                'Yes' if product.is_active else 'No',
                product.views,
                product.purchases
            ])
        
        return response
    
    else:
        return HttpResponse('Invalid export type', status=400)


@login_required
def customer_list(request):
    """Customer list view for staff"""
    if not request.user.is_staff:
        return render(request, 'dashboard/403.html', status=403)
    
    from django.contrib.auth import get_user_model
    from django.core.paginator import Paginator
    from django.db.models import Count, Sum
    
    User = get_user_model()
    
    # Get customers with order statistics
    customers = User.objects.annotate(
        order_count=Count('orders'),
        total_spent=Sum('orders__total_amount')
    ).order_by('-date_joined')
    
    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        customers = customers.filter(
            Q(email__icontains=search_query) |
            Q(full_name__icontains=search_query)
        )
    
    # Pagination
    paginator = Paginator(customers, 25)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'customers': page_obj,
        'search_query': search_query,
    }
    return render(request, 'dashboard/customer_list.html', context)

