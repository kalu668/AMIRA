"""
Store Services Module
Business logic separated from views for better organization and testability.
"""
from decimal import Decimal
from django.db import transaction
from django.db.models import Q
from .models import (
    Product, Category, Cart, CartItem, 
    Order, OrderItem, Wishlist, ProductInquiry
)


class ProductService:
    """Service class for product-related operations"""
    
    @staticmethod
    def get_active_products():
        """Get all active products with optimized queries"""
        return Product.objects.filter(
            is_active=True
        ).select_related('category').prefetch_related('gallery_images')
    
    @staticmethod
    def get_featured_products(limit=8):
        """Get featured products for homepage"""
        return Product.objects.filter(
            is_active=True,
            is_featured=True
        ).select_related('category')[:limit]
    
    @staticmethod
    def get_sale_products(limit=12):
        """Get products on sale"""
        return Product.objects.filter(
            is_active=True,
            discount_price__isnull=False
        ).select_related('category')[:limit]
    
    @staticmethod
    def filter_products(queryset, filters: dict):
        """
        Apply filters to product queryset
        
        Args:
            queryset: Base product queryset
            filters: Dict with filter parameters
                - category_slug: Filter by category
                - collection: Filter by tags
                - sale: Filter only discounted items
                - karat: Filter by gold karat
                - search: Search in product name
                - min_price: Minimum price filter
                - max_price: Maximum price filter
        """
        if filters.get('category_slug'):
            queryset = queryset.filter(category__slug=filters['category_slug'])
        
        if filters.get('collection'):
            queryset = queryset.filter(tags__icontains=filters['collection'])
        
        if filters.get('sale'):
            queryset = queryset.filter(discount_price__isnull=False)
        
        if filters.get('karat'):
            queryset = queryset.filter(karat=filters['karat'])
        
        if filters.get('search'):
            search_term = filters['search']
            queryset = queryset.filter(
                Q(name__icontains=search_term) |
                Q(description__icontains=search_term) |
                Q(tags__icontains=search_term)
            )
        
        if filters.get('min_price'):
            queryset = queryset.filter(price__gte=filters['min_price'])
        
        if filters.get('max_price'):
            queryset = queryset.filter(price__lte=filters['max_price'])
        
        return queryset
    
    @staticmethod
    def sort_products(queryset, sort_by: str):
        """Apply sorting to product queryset"""
        valid_sorts = {
            'price': 'price',
            '-price': '-price',
            'price_low': 'price',
            'price_high': '-price',
            'name': 'name',
            'newest': '-created_at',
            '-created_at': '-created_at',
            'weight_grams': 'weight_grams',
            'popular': '-views',
        }
        
        order_field = valid_sorts.get(sort_by, '-created_at')
        return queryset.order_by(order_field)
    
    @staticmethod
    def get_related_products(product, limit=4):
        """Get related products based on category"""
        return Product.objects.filter(
            category=product.category,
            is_active=True
        ).exclude(id=product.id).select_related('category')[:limit]
    
    @staticmethod
    def serialize_product(product):
        """Serialize product for JSON response"""
        image_url = '/static/images/hero-gold-jewelry.jpg'
        
        if product.gallery_images.exists():
            image_url = product.gallery_images.first().image.url
        elif product.image:
            image_url = product.image.url if hasattr(product.image, 'url') else f'/media/{product.image}'
        
        return {
            'id': str(product.id),
            'name': product.name,
            'slug': product.slug,
            'category': product.category.name if product.category else '',
            'price': float(product.current_price),
            'original_price': float(product.price) if product.has_discount else None,
            'discount_percent': product.discount_percent if product.has_discount else 0,
            'has_discount': product.has_discount,
            'image_url': image_url,
            'karat': product.karat,
            'availability': product.availability,
        }


class CartService:
    """Service class for cart operations"""
    
    @staticmethod
    def get_or_create_cart(user):
        """Get or create cart for user"""
        cart, _ = Cart.objects.get_or_create(user=user)
        return cart
    
    @staticmethod
    def add_item(user, product, quantity=1):
        """
        Add item to cart
        
        Returns:
            tuple: (cart_item, created)
        """
        cart = CartService.get_or_create_cart(user)
        
        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            defaults={'quantity': quantity}
        )
        
        if not created:
            cart_item.quantity += quantity
            cart_item.save()
        
        return cart_item, created
    
    @staticmethod
    def update_item_quantity(user, item_id, action):
        """
        Update cart item quantity
        
        Args:
            action: 'increase', 'decrease', or 'remove'
        
        Returns:
            tuple: (success, message)
        """
        try:
            cart_item = CartItem.objects.get(id=item_id, cart__user=user)
        except CartItem.DoesNotExist:
            return False, "Item not found in cart"
        
        if action == 'increase':
            cart_item.quantity += 1
            cart_item.save()
            return True, "Quantity increased"
        
        elif action == 'decrease':
            if cart_item.quantity > 1:
                cart_item.quantity -= 1
                cart_item.save()
                return True, "Quantity decreased"
            else:
                cart_item.delete()
                return True, "Item removed from cart"
        
        elif action == 'remove':
            cart_item.delete()
            return True, "Item removed from cart"
        
        return False, "Invalid action"
    
    @staticmethod
    def remove_item(user, item_id):
        """Remove item from cart"""
        deleted, _ = CartItem.objects.filter(
            id=item_id, 
            cart__user=user
        ).delete()
        return deleted > 0
    
    @staticmethod
    def clear_cart(user):
        """Clear all items from cart"""
        cart = CartService.get_or_create_cart(user)
        cart.items.all().delete()
        return True
    
    @staticmethod
    def get_cart_summary(user):
        """Get cart summary for API response"""
        cart = CartService.get_or_create_cart(user)
        return {
            'total_items': cart.total_items,
            'total_price': float(cart.total_price),
            'items': [
                {
                    'id': item.id,
                    'product_name': item.product.name,
                    'quantity': item.quantity,
                    'price': float(item.product.current_price),
                    'subtotal': float(item.subtotal),
                }
                for item in cart.items.select_related('product')
            ]
        }


class OrderService:
    """Service class for order operations"""
    
    @staticmethod
    @transaction.atomic
    def create_order(user, shipping_data: dict, payment_data: dict):
        """
        Create order from user's cart
        
        Args:
            shipping_data: Dict with shipping details
            payment_data: Dict with payment method and plan
        
        Returns:
            Order instance
        """
        cart = CartService.get_or_create_cart(user)
        
        if cart.total_items == 0:
            raise ValueError("Cart is empty")
        
        # Create order
        order = Order.objects.create(
            user=user,
            shipping_name=shipping_data['name'],
            shipping_phone=shipping_data['phone'],
            shipping_email=shipping_data['email'],
            shipping_address=shipping_data['address'],
            shipping_city=shipping_data['city'],
            shipping_country=shipping_data['country'],
            payment_method=payment_data.get('method', 'crypto'),
            payment_plan=payment_data.get('plan', 'full'),
            notes=payment_data.get('notes', ''),
            subtotal=cart.total_price,
            shipping_cost=Decimal('0'),
            total=cart.total_price
        )
        
        # Create order items
        for cart_item in cart.items.select_related('product'):
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                product_name=cart_item.product.name,
                product_karat=cart_item.product.karat,
                product_weight=cart_item.product.weight_grams,
                price=cart_item.product.current_price,
                quantity=cart_item.quantity
            )
            
            # Increment purchase count
            cart_item.product.increment_purchase()
        
        # Clear cart
        cart.items.all().delete()
        
        return order
    
    @staticmethod
    def get_user_orders(user):
        """Get all orders for user"""
        return Order.objects.filter(
            user=user
        ).prefetch_related('items').order_by('-created_at')
    
    @staticmethod
    def get_order(user, order_id):
        """Get specific order for user"""
        return Order.objects.filter(
            user=user,
            id=order_id
        ).prefetch_related('items', 'items__product').first()


class WishlistService:
    """Service class for wishlist operations"""
    
    @staticmethod
    def get_user_wishlist(user):
        """Get user's wishlist items"""
        return Wishlist.objects.filter(
            user=user
        ).select_related('product', 'product__category')
    
    @staticmethod
    def add_to_wishlist(user, product):
        """Add product to wishlist"""
        wishlist, created = Wishlist.objects.get_or_create(
            user=user,
            product=product
        )
        return wishlist, created
    
    @staticmethod
    def remove_from_wishlist(user, product_id):
        """Remove product from wishlist"""
        deleted, _ = Wishlist.objects.filter(
            user=user,
            product_id=product_id
        ).delete()
        return deleted > 0
    
    @staticmethod
    def is_in_wishlist(user, product):
        """Check if product is in user's wishlist"""
        if not user.is_authenticated:
            return False
        return Wishlist.objects.filter(user=user, product=product).exists()


class InquiryService:
    """Service class for product inquiries"""
    
    @staticmethod
    def create_inquiry(product, user, data: dict):
        """Create product inquiry"""
        return ProductInquiry.objects.create(
            product=product,
            user=user if user.is_authenticated else None,
            name=data['name'],
            email=data['email'],
            phone=data['phone'],
            message=data['message']
        )
