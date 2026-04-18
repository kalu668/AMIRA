from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from store.models import Product, Category, Order
from reviews.models import Review


def home(request):
    """Landing page"""
    featured_products = Product.objects.filter(is_active=True, is_featured=True)[:8]
    categories = Category.objects.filter(is_active=True).prefetch_related('products')[:6]
    
    # Get sample products with images for each category (for category showcase)
    category_showcase = []
    for category in categories:
        products_with_images = category.products.filter(
            is_active=True,
            gallery_images__isnull=False
        ).distinct()[:4]  # Get 4 sample products per category
        category_showcase.append({
            'category': category,
            'sample_products': products_with_images
        })
    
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
    from django.conf import settings as django_settings
    landing_videos = LandingPageVideo.objects.filter(is_active=True).order_by('order')
    featured_store_videos = StoreVideo.objects.filter(is_active=True, featured=True).order_by('order')

    # Showcase video slot metadata (used by _video_showcase.html).
    # Only include slots whose showcase_N.mp4 file actually exists in MEDIA_ROOT/videos/.
    _video_meta = [
        {'n': 1,  'title': 'Gold Ring Collection',   'desc': 'Explore our stunning range of 22K and 24K gold rings'},
        {'n': 2,  'title': 'Necklace Collection',     'desc': 'Beautiful gold necklaces for every occasion'},
        {'n': 3,  'title': 'Bracelet Collection',     'desc': 'Elegant gold bracelets and bangles'},
        {'n': 4,  'title': 'Wedding Collection',      'desc': 'Bridal jewelry for your special day'},
        {'n': 5,  'title': 'Earrings Collection',     'desc': 'Gold earrings in classic and modern styles'},
        {'n': 6,  'title': 'Visit Our Store',         'desc': 'Take a virtual tour of our Dubai showroom'},
        {'n': 7,  'title': 'Luxury Collection',       'desc': 'Premium gold pieces from our exclusive collection'},
        {'n': 8,  'title': 'Craftsmanship',           'desc': 'Watch our artisans create perfect gold jewelry'},
        {'n': 9,  'title': 'Gold Details',            'desc': 'Close-up views of intricate gold work'},
        {'n': 10, 'title': 'Special Occasions',       'desc': 'Perfect jewelry for weddings and celebrations'},
        {'n': 11, 'title': 'Traditional Designs',     'desc': 'Classic Arabic & Middle Eastern gold jewelry heritage'},
        {'n': 12, 'title': "Men's Gold Collection",   'desc': 'Bold and sophisticated gold pieces designed for men'},
    ]
    import os as _os
    _videos_dir = _os.path.join(django_settings.MEDIA_ROOT, 'videos')
    showcase_slots = [
        slot for slot in _video_meta
        if _os.path.isfile(_os.path.join(_videos_dir, f'showcase_{slot["n"]}.mp4'))
    ]
    # If no videos have been imported yet, show all slots (browser will hide missing ones)
    if not showcase_slots:
        showcase_slots = _video_meta
    
    # Get sample collection images (one product image per collection)
    collection_images = {}
    try:
        # Get DIFFERENT products with gallery images for each collection theme
        from django.db.models import Q
        
        # Wedding - Sets category
        collection_images['wedding'] = Product.objects.filter(
            category__name='Sets',
            gallery_images__isnull=False
        ).distinct().first()
        
        # Luxury - High weight or high price
        collection_images['luxury'] = Product.objects.filter(
            weight_grams__gte=30,
            gallery_images__isnull=False
        ).exclude(
            id=collection_images['wedding'].id if collection_images.get('wedding') else None
        ).distinct().first()
        
        # Affordable - Rings category, lower price
        collection_images['affordable'] = Product.objects.filter(
            category__name='Rings',
            price__lte=1500,
            gallery_images__isnull=False
        ).exclude(
            id__in=[p.id for p in collection_images.values() if p]
        ).distinct().first()
        
        # New - Earrings (most recent)
        collection_images['new'] = Product.objects.filter(
            category__name='Earrings',
            gallery_images__isnull=False
        ).exclude(
            id__in=[p.id for p in collection_images.values() if p]
        ).distinct().order_by('-created_at').first()
        
        # Sale - Bracelets
        collection_images['sale'] = Product.objects.filter(
            category__name='Bracelets',
            gallery_images__isnull=False
        ).exclude(
            id__in=[p.id for p in collection_images.values() if p]
        ).distinct().first()
        
        # Limited - Necklaces or Pendants with 24K
        collection_images['limited'] = Product.objects.filter(
            Q(category__name='Necklaces') | Q(category__name='Pendants'),
            gallery_images__isnull=False
        ).exclude(
            id__in=[p.id for p in collection_images.values() if p]
        ).distinct().first()
    except Exception as e:
        print(f"Error getting collection images: {e}")
    
    context = {
        'featured_products': featured_products,
        'categories': categories,
        'category_showcase': category_showcase,  # Categories with sample products
        'collection_images': collection_images,  # Images for collections
        'reviews': reviews,  # For "What Our Customers Say" section
        'total_reviews': total_reviews,
        'rotating_reviews': rotating_reviews,  # For top carousel
        'landing_videos': landing_videos,
        'featured_store_videos': featured_store_videos,
        'showcase_slots': showcase_slots,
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


def certificate(request):
    """Dubai Gold Company Certificate page"""
    return render(request, 'dashboard/certificate.html')

