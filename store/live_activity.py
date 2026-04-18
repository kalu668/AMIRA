from django.db import models
from django.conf import settings
from django.utils import timezone
from datetime import timedelta
import random


class LiveActivity(models.Model):
    """Track live activities for FOMO notifications"""
    
    ACTIVITY_TYPES = [
        ('purchase', 'Purchase'),
        ('view', 'Product View'),
        ('cart_add', 'Added to Cart'),
        ('wishlist_add', 'Added to Wishlist'),
        ('review', 'Left Review'),
    ]
    
    activity_type = models.CharField(max_length=20, choices=ACTIVITY_TYPES)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    customer_name = models.CharField(max_length=100, help_text="Display name for anonymity")
    product_name = models.CharField(max_length=255, blank=True)
    product_id = models.UUIDField(null=True, blank=True)
    location = models.CharField(max_length=100, blank=True, help_text="City or country")
    
    # Meta
    created_at = models.DateTimeField(auto_now_add=True)
    is_real = models.BooleanField(default=True, help_text="False for simulated activity")
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
        ]
    
    def __str__(self):
        return f"{self.customer_name} - {self.get_activity_type_display()}"
    
    @classmethod
    def create_activity(cls, activity_type, user=None, product=None):
        """Create a new activity record"""
        from store.models import Product
        
        # Generate anonymous customer name
        first_names = ['Sarah', 'Ahmed', 'John', 'Maria', 'David', 'Lisa', 'Omar', 'Emma', 'Ali', 'Sophie']
        customer_name = f"{random.choice(first_names)} {chr(random.randint(65, 90))}."
        
        # Get location
        locations = ['Dubai', 'Abu Dhabi', 'London', 'New York', 'Paris', 'Tokyo', 'Singapore']
        location = random.choice(locations)
        
        product_name = ''
        product_id = None
        
        if product:
            product_name = product.name
            product_id = product.id
        
        return cls.objects.create(
            activity_type=activity_type,
            user=user,
            customer_name=customer_name,
            product_name=product_name,
            product_id=product_id,
            location=location,
            is_real=user is not None
        )
    
    @classmethod
    def get_recent_activities(cls, limit=5):
        """Get recent activities for display"""
        recent = cls.objects.filter(
            created_at__gte=timezone.now() - timedelta(hours=1)
        )[:limit]
        
        # If not enough real activities, add simulated ones
        if recent.count() < limit:
            cls._generate_simulated_activities(limit - recent.count())
            recent = cls.objects.filter(
                created_at__gte=timezone.now() - timedelta(hours=1)
            )[:limit]
        
        return recent
    
    @classmethod
    def _generate_simulated_activities(cls, count=3):
        """Generate simulated activities for demo purposes"""
        from store.models import Product
        
        activity_types = ['purchase', 'view', 'cart_add', 'wishlist_add']
        products = Product.objects.filter(is_active=True).order_by('?')[:count]
        
        for i in range(count):
            product = products[i] if i < len(products) else None
            activity_type = random.choice(activity_types)
            
            cls.create_activity(
                activity_type=activity_type,
                user=None,
                product=product
            )


class StockAlert(models.Model):
    """Track low stock alerts for FOMO"""
    product = models.ForeignKey('store.Product', on_delete=models.CASCADE, related_name='stock_alerts')
    stock_level = models.PositiveIntegerField()
    alert_type = models.CharField(
        max_length=20,
        choices=[
            ('low_stock', 'Low Stock'),
            ('very_low', 'Very Low Stock'),
            ('last_items', 'Last Items'),
        ]
    )
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.product.name} - {self.get_alert_type_display()}"
    
    @classmethod
    def create_alert(cls, product):
        """Create stock alert based on product stock level"""
        if product.stock_quantity <= 2:
            alert_type = 'last_items'
        elif product.stock_quantity <= 5:
            alert_type = 'very_low'
        elif product.stock_quantity <= 10:
            alert_type = 'low_stock'
        else:
            return None
        
        # Deactivate old alerts for this product
        cls.objects.filter(product=product, is_active=True).update(is_active=False)
        
        return cls.objects.create(
            product=product,
            stock_level=product.stock_quantity,
            alert_type=alert_type,
            is_active=True
        )
    
    @classmethod
    def get_active_alerts(cls, limit=5):
        """Get active stock alerts"""
        return cls.objects.filter(is_active=True)[:limit]
