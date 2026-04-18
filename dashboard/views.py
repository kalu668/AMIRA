from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from store.models import Product, Category, Order
from reviews.models import Review


def home(request):
    """Landing page"""
    featured_products = Product.objects.filter(is_active=True, is_featured=True)[:8]
    categories = Category.objects.filter(is_active=True)[:6]
    
    # Get reviews for "What Our Customers Say" section (top 6 with highest ratings)
    reviews = Review.objects.filter(
        is_approved=True,
        rating__gte=4  # 4+ stars only
    ).select_related('product').order_by('-rating', '-created_at')[:6]
    
    total_reviews = Review.objects.filter(is_approved=True).count()
    
    # Get rotating reviews (top 5 with photos for carousel)
    rotating_reviews = Review.objects.filter(
        is_approved=True, 
        show_on_homepage=True
    ).exclude(
        customer_image__isnull=True, 
        customer_image__exact=''
    ).select_related('product')[:5]
    
    # Get videos
    from dashboard.models import LandingPageVideo, StoreVideo
    landing_videos = LandingPageVideo.objects.filter(is_active=True).order_by('order')
    featured_store_videos = StoreVideo.objects.filter(is_active=True, featured=True).order_by('order')
    
    context = {
        'featured_products': featured_products,
        'categories': categories,
        'reviews': reviews,  # For "What Our Customers Say" section
        'total_reviews': total_reviews,
        'rotating_reviews': rotating_reviews,  # For top carousel
        'landing_videos': landing_videos,
        'featured_store_videos': featured_store_videos,
    }
    return render(request, 'home.html', context)


@login_required
def dashboard(request):
    """User dashboard with cart and wishlist integration"""
    from store.models import Cart, Wishlist
    
    user = request.user
    
    # Get cart
    cart, _ = Cart.objects.get_or_create(user=user)
    
    # Get wishlist items
    wishlist_items = Wishlist.objects.filter(user=user).select_related('product')
    wishlist_count = wishlist_items.count()
    
    # Get inquiries and orders
    inquiries = user.productinquiry_set.all().order_by('-created_at')[:5]
    orders = user.orders.all().order_by('-created_at')[:5]
    order_count = user.orders.count()
    
    context = {
        'cart': cart,
        'wishlist_items': wishlist_items,
        'wishlist_count': wishlist_count,
        'inquiries': inquiries,
        'orders': orders,
        'order_count': order_count,
    }
    return render(request, 'dashboard/dashboard.html', context)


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

