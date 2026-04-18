"""API endpoint for rotating media on landing page"""
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from store.models import Product, ProductImage
from dashboard.models import StoreVideo
import random


@require_GET
def get_random_media(request):
    """Return random products with images/videos for landing page rotation"""
    
    # Get random featured products (8)
    featured_products = list(Product.objects.filter(
        is_active=True,
        gallery_images__isnull=False
    ).distinct().values('id', 'name', 'karat', 'weight_grams'))
    
    if len(featured_products) > 8:
        featured_products = random.sample(featured_products, 8)
    
    # Get product images for featured products
    featured_with_images = []
    for product in featured_products:
        images = list(ProductImage.objects.filter(
            product_id=product['id']
        ).values_list('image', flat=True))
        
        if images:
            featured_with_images.append({
                'id': product['id'],
                'name': product['name'],
                'karat': product['karat'],
                'weight_grams': product['weight_grams'],
                'image': random.choice(images) if images else None
            })
    
    # Get random collection images
    from django.db.models import Q
    collections = {}
    
    # Wedding - Sets
    wedding = Product.objects.filter(
        category__name='Sets',
        gallery_images__isnull=False
    ).distinct().order_by('?').first()
    if wedding and wedding.gallery_images.first():
        collections['wedding'] = {
            'id': wedding.id,
            'image': wedding.gallery_images.first().image.url
        }
    
    # Luxury - High weight
    luxury = Product.objects.filter(
        weight_grams__gte=30,
        gallery_images__isnull=False
    ).distinct().order_by('?').first()
    if luxury and luxury.gallery_images.first():
        collections['luxury'] = {
            'id': luxury.id,
            'image': luxury.gallery_images.first().image.url
        }
    
    # Affordable - Rings
    affordable = Product.objects.filter(
        category__name='Rings',
        gallery_images__isnull=False
    ).distinct().order_by('?').first()
    if affordable and affordable.gallery_images.first():
        collections['affordable'] = {
            'id': affordable.id,
            'image': affordable.gallery_images.first().image.url
        }
    
    # New - Earrings
    new = Product.objects.filter(
        category__name='Earrings',
        gallery_images__isnull=False
    ).distinct().order_by('?').first()
    if new and new.gallery_images.first():
        collections['new'] = {
            'id': new.id,
            'image': new.gallery_images.first().image.url
        }
    
    # Sale - Bracelets
    sale = Product.objects.filter(
        category__name='Bracelets',
        gallery_images__isnull=False
    ).distinct().order_by('?').first()
    if sale and sale.gallery_images.first():
        collections['sale'] = {
            'id': sale.id,
            'image': sale.gallery_images.first().image.url
        }
    
    # Limited - Necklaces/Pendants
    limited = Product.objects.filter(
        Q(category__name='Necklaces') | Q(category__name='Pendants'),
        gallery_images__isnull=False
    ).distinct().order_by('?').first()
    if limited and limited.gallery_images.first():
        collections['limited'] = {
            'id': limited.id,
            'image': limited.gallery_images.first().image.url
        }
    
    # Get random category showcase (4 products per category)
    from store.models import Category
    categories_showcase = {}
    categories = Category.objects.filter(is_active=True)[:6]
    
    for category in categories:
        products = list(Product.objects.filter(
            category=category,
            is_active=True,
            gallery_images__isnull=False
        ).distinct().order_by('?')[:4])
        
        categories_showcase[category.slug] = []
        for product in products:
            img = product.gallery_images.first()
            if img:
                categories_showcase[category.slug].append({
                    'id': product.id,
                    'name': product.name,
                    'image': img.image.url
                })
    
    # Get random videos
    all_videos = list(StoreVideo.objects.filter(
        is_active=True
    ).values('id', 'title', 'description', 'video_file'))
    
    # Shuffle and take 10
    random.shuffle(all_videos)
    showcase_videos = all_videos[:10]
    
    return JsonResponse({
        'success': True,
        'featured_products': featured_with_images,
        'collections': collections,
        'categories': categories_showcase,
        'videos': showcase_videos
    })
