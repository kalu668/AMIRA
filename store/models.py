import uuid
from decimal import Decimal
from django.db import models
from django.conf import settings
from django.utils.text import slugify


class Category(models.Model):
    """Gold product categories"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='categories/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
        ordering = ['order', 'name']
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name


class Product(models.Model):
    """Gold products for sale"""
    
    GOLD_KARAT_CHOICES = [
        ('24k', '24 Karat (99.9% Pure)'),
        ('22k', '22 Karat (91.7% Pure)'),
        ('21k', '21 Karat (87.5% Pure)'),
        ('18k', '18 Karat (75% Pure)'),
        ('14k', '14 Karat (58.3% Pure)'),
        ('10k', '10 Karat (41.7% Pure)'),
    ]
    
    AVAILABILITY_CHOICES = [
        ('in_stock', 'In Stock'),
        ('low_stock', 'Low Stock'),
        ('out_of_stock', 'Out of Stock'),
        ('pre_order', 'Pre-Order'),
    ]
    
    GOLD_COLOR_CHOICES = [
        ('yellow', 'Yellow Gold'),
        ('white', 'White Gold'),
        ('rose', 'Rose Gold'),
        ('champagne', 'Champagne Gold'),
        ('green', 'Green Gold'),
        ('red', 'Red Gold'),
        ('black', 'Black Gold'),
        ('blue', 'Blue Gold'),
        ('purple', 'Purple Gold'),
        ('tri_color', 'Tri-Color'),
        ('two_tone', 'Two-Tone'),
        ('mixed', 'Mixed Metals'),
    ]
    
    STYLE_CHOICES = [
        ('classic', 'Classic'),
        ('modern', 'Modern'),
        ('vintage', 'Vintage'),
        ('minimalist', 'Minimalist'),
        ('bohemian', 'Bohemian'),
        ('luxury', 'Luxury'),
        ('traditional', 'Traditional'),
        ('contemporary', 'Contemporary'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    
    # Gold specifications
    karat = models.CharField(max_length=10, choices=GOLD_KARAT_CHOICES, default='22k')
    gold_color = models.CharField(max_length=20, choices=GOLD_COLOR_CHOICES, default='yellow', help_text="Gold color/finish")
    weight_grams = models.DecimalField(max_digits=10, decimal_places=2, help_text="Weight in grams")
    style = models.CharField(max_length=20, choices=STYLE_CHOICES, default='classic', help_text="Jewelry style")
    
    # Search & Discovery (NEW)
    tags = models.TextField(blank=True, help_text="Comma-separated tags for search (e.g., wedding, engagement, gift)")
    ai_tags = models.TextField(blank=True, help_text="AI-generated tags (auto-populated)")
    
    # Pricing
    price = models.DecimalField(max_digits=12, decimal_places=2)
    discount_price = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    
    # Images (Extended for bulk upload)
    image = models.ImageField(upload_to='products/')
    image_2 = models.ImageField(upload_to='products/', blank=True, null=True)
    image_3 = models.ImageField(upload_to='products/', blank=True, null=True)
    image_4 = models.ImageField(upload_to='products/', blank=True, null=True)
    image_5 = models.ImageField(upload_to='products/', blank=True, null=True)
    image_6 = models.ImageField(upload_to='products/', blank=True, null=True)
    image_7 = models.ImageField(upload_to='products/', blank=True, null=True)
    image_8 = models.ImageField(upload_to='products/', blank=True, null=True)
    image_9 = models.ImageField(upload_to='products/', blank=True, null=True)
    image_10 = models.ImageField(upload_to='products/', blank=True, null=True)
    video = models.FileField(upload_to='products/videos/', blank=True, null=True)
    youtube_video_id = models.CharField(max_length=20, blank=True, null=True, help_text="YouTube video ID (e.g., dQw4w9WgXcQ)")
    
    # Status
    availability = models.CharField(max_length=20, choices=AVAILABILITY_CHOICES, default='in_stock')
    stock_quantity = models.PositiveIntegerField(default=0, help_text="Current stock count")
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    
    # Stats
    views = models.PositiveIntegerField(default=0)
    purchases = models.PositiveIntegerField(default=0, help_text="Total times purchased")
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
        ordering = ['-created_at']
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.name}-{str(self.id)[:8]}")
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name
    
    @property
    def current_price(self):
        return self.discount_price if self.discount_price else self.price
    
    @property
    def has_discount(self):
        return self.discount_price is not None and self.discount_price < self.price
    
    @property
    def discount_percent(self):
        if self.has_discount:
            return int(((self.price - self.discount_price) / self.price) * 100)
        return 0
    
    @property
    def is_low_stock(self):
        """Check if stock is low (less than 5 items)"""
        return self.stock_quantity > 0 and self.stock_quantity <= 5
    
    def get_image_url(self):
        """Get product image URL - supports static files"""
        if self.image:
            img_str = str(self.image)
            # If it's a relative path, serve from static
            if not img_str.startswith('http'):
                from django.templatetags.static import static
                return static(img_str)
            return img_str
        return '/static/images/placeholder.jpg'
    
    def get_all_images(self):
        """Get all product image URLs"""
        from django.templatetags.static import static
        images = []
        for field in [self.image, self.image_2, self.image_3, self.image_4, self.image_5,
                      self.image_6, self.image_7, self.image_8, self.image_9, self.image_10]:
            if field:
                img_str = str(field)
                if not img_str.startswith('http'):
                    images.append(static(img_str))
                else:
                    images.append(img_str)
        return images
    
    @property
    def stock_status_display(self):
        """User-friendly stock status message"""
        if self.stock_quantity == 0:
            return "Out of Stock"
        elif self.stock_quantity <= 3:
            return f"Only {self.stock_quantity} left!"
        elif self.stock_quantity <= 10:
            return f"{self.stock_quantity} in stock"
        else:
            return "In Stock"
    
    def get_similar_products(self, limit=4):
        """Get similar products based on category, color, style, and karat"""
        similar = Product.objects.filter(
            is_active=True,
            category=self.category
        ).exclude(id=self.id)
        
        # Prioritize same color and style
        same_attributes = similar.filter(
            gold_color=self.gold_color,
            style=self.style
        )[:limit]
        
        if same_attributes.count() >= limit:
            return same_attributes
        
        # If not enough, add by category only
        remaining = limit - same_attributes.count()
        additional = similar.exclude(
            id__in=[p.id for p in same_attributes]
        )[:remaining]
        
        return list(same_attributes) + list(additional)
    
    def get_customers_also_bought(self, limit=4):
        """Get products that were bought together with this product"""
        from django.db.models import Count
        
        # Find orders containing this product
        orders_with_this = OrderItem.objects.filter(
            product=self
        ).values_list('order_id', flat=True)
        
        # Find other products in those orders
        also_bought = Product.objects.filter(
            is_active=True,
            order_items__order_id__in=orders_with_this
        ).exclude(id=self.id).annotate(
            times_bought_together=Count('id')
        ).order_by('-times_bought_together', '-purchases')[:limit]
        
        return also_bought
    
    def increment_view(self):
        """Increment product view count"""
        self.views += 1
        self.save(update_fields=['views'])
    
    def increment_purchase(self):
        """Increment purchase count"""
        self.purchases += 1
        self.save(update_fields=['purchases'])


class Wishlist(models.Model):
    """User wishlist for products"""
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='wishlists')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='wishlisted_by')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'product']
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.email} - {self.product.name}"


class ProductInquiry(models.Model):
    """Customer inquiries about products"""
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('contacted', 'Contacted'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='inquiries')
    
    # Contact info (for non-logged users)
    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    admin_notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Product Inquiry'
        verbose_name_plural = 'Product Inquiries'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Inquiry: {self.product.name} by {self.name}"


class Cart(models.Model):
    """Shopping cart for users"""
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='cart')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Cart - {self.user.email}"
    
    @property
    def total_items(self):
        return sum(item.quantity for item in self.items.all())
    
    @property
    def total_price(self):
        return sum(item.subtotal for item in self.items.all())


class CartItem(models.Model):
    """Items in a shopping cart"""
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['cart', 'product']
    
    def __str__(self):
        return f"{self.quantity}x {self.product.name}"
    
    @property
    def subtotal(self):
        return self.product.current_price * self.quantity


class Order(models.Model):
    """Customer orders"""
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
    
    PAYMENT_CHOICES = [
        ('crypto', 'Cryptocurrency'),
    ]
    
    PAYMENT_PLAN_CHOICES = [
        ('full', 'Full Payment Now'),
        ('deposit', '50% Deposit - 50% After 1 Week'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='orders')
    order_number = models.CharField(max_length=20, unique=True, editable=False)
    
    # Shipping Information
    shipping_name = models.CharField(max_length=255)
    shipping_phone = models.CharField(max_length=20)
    shipping_email = models.EmailField()
    shipping_address = models.TextField()
    shipping_city = models.CharField(max_length=100)
    shipping_country = models.CharField(max_length=100)
    
    # Order Details
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES, default='crypto')
    payment_plan = models.CharField(max_length=20, choices=PAYMENT_PLAN_CHOICES, default='full')
    payment_id = models.CharField(max_length=100, blank=True, null=True, help_text="NOWPayments payment ID")
    payment_status = models.CharField(max_length=20, default='pending', help_text="Payment status: pending/paid/failed")
    deposit_paid = models.BooleanField(default=False)
    deposit_paid_date = models.DateTimeField(null=True, blank=True)
    final_payment_due_date = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True, help_text="Special instructions")
    admin_notes = models.TextField(blank=True)
    
    # Totals
    subtotal = models.DecimalField(max_digits=12, decimal_places=2)
    shipping_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=12, decimal_places=2)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Order'
        verbose_name_plural = 'Orders'
        ordering = ['-created_at']
    
    def save(self, *args, **kwargs):
        if not self.order_number:
            import random
            import string
            self.order_number = 'AMN' + ''.join(random.choices(string.digits, k=8))
        
        super().save(*args, **kwargs)
        
        # Set final payment due date if using deposit plan (after save so created_at is set)
        if self.payment_plan == 'deposit' and not self.final_payment_due_date and self.created_at:
            from datetime import timedelta
            self.final_payment_due_date = self.created_at + timedelta(days=7)
            super().save(update_fields=['final_payment_due_date'])
    
    @property
    def deposit_amount(self):
        """50% deposit amount"""
        return self.total * Decimal('0.5') if self.payment_plan == 'deposit' else Decimal('0')
    
    @property
    def remaining_amount(self):
        """Remaining balance after deposit"""
        return self.total * Decimal('0.5') if self.payment_plan == 'deposit' else Decimal('0')
    
    @property
    def is_awaiting_final_payment(self):
        """Check if order is awaiting final payment"""
        return self.payment_plan == 'deposit' and self.deposit_paid and self.status not in ['delivered', 'cancelled']
    
    def __str__(self):
        return f"Order {self.order_number}"
    
    @property
    def status_color(self):
        colors = {
            'pending': 'warning',
            'confirmed': 'info',
            'processing': 'primary',
            'shipped': 'secondary',
            'delivered': 'success',
            'cancelled': 'danger',
        }
        return colors.get(self.status, 'secondary')


class ProductImage(models.Model):
    """Product gallery images - support multiple images per product"""
    
    VARIATION_TYPE_CHOICES = [
        ('main', 'Main Product Image'),
        ('angle1', 'Angle View 1'),
        ('angle2', 'Angle View 2'),
        ('angle3', 'Angle View 3'),
        ('detail', 'Detail Shot'),
        ('lifestyle', 'Lifestyle/Worn'),
        ('packaging', 'Packaging'),
        ('video_thumbnail', 'Video Thumbnail'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='gallery_images')
    image = models.ImageField(upload_to='products/gallery/%Y/%m/')
    
    # Metadata
    variation_type = models.CharField(max_length=50, choices=VARIATION_TYPE_CHOICES, default='main')
    is_primary = models.BooleanField(default=False, help_text="Primary image for product listing")
    alt_text = models.CharField(max_length=255, blank=True, help_text="SEO alt text for image")
    
    # Ordering
    order = models.PositiveIntegerField(default=0, help_text="Display order in gallery")
    
    # Metadata
    uploaded_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', 'uploaded_at']
        verbose_name = 'Product Image'
        verbose_name_plural = 'Product Images'
        unique_together = [['product', 'order']]
    
    def __str__(self):
        return f"{self.product.name} - {self.get_variation_type_display()}"
    
    def save(self, *args, **kwargs):
        # Only one primary image per product
        if self.is_primary:
            ProductImage.objects.filter(product=self.product, is_primary=True).exclude(id=self.id).update(is_primary=False)
        super().save(*args, **kwargs)


class OrderItem(models.Model):
    """Items within an order"""
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, related_name='order_items')
    product_name = models.CharField(max_length=255)
    product_karat = models.CharField(max_length=10)
    product_weight = models.DecimalField(max_digits=10, decimal_places=2)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)
    
    def __str__(self):
        return f"{self.quantity}x {self.product_name}"
    
    @property
    def subtotal(self):
        return self.price * self.quantity


class SocialMediaPost(models.Model):
    """Customer posts from Instagram/TikTok featuring products"""
    
    PLATFORM_CHOICES = [
        ('instagram', 'Instagram'),
        ('tiktok', 'TikTok'),
        ('facebook', 'Facebook'),
        ('twitter', 'Twitter/X'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    platform = models.CharField(max_length=20, choices=PLATFORM_CHOICES)
    post_url = models.URLField(help_text="Link to original post")
    post_id = models.CharField(max_length=100, unique=True, help_text="Platform-specific post ID")
    
    # Content
    author_username = models.CharField(max_length=100)
    author_profile_url = models.URLField(blank=True)
    caption = models.TextField(blank=True)
    media_url = models.URLField(help_text="Image or video URL")
    media_type = models.CharField(max_length=10, choices=[('image', 'Image'), ('video', 'Video')], default='image')
    
    # Associations
    products = models.ManyToManyField(Product, related_name='social_posts', blank=True)
    
    # Engagement metrics
    likes_count = models.PositiveIntegerField(default=0)
    comments_count = models.PositiveIntegerField(default=0)
    
    # Display settings
    is_featured = models.BooleanField(default=False, help_text="Show on homepage")
    is_approved = models.BooleanField(default=False, help_text="Admin approved for display")
    
    # Timestamps
    posted_at = models.DateTimeField(help_text="When post was created on social platform")
    imported_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-posted_at']
        verbose_name = 'Social Media Post'
        verbose_name_plural = 'Social Media Posts'
    
    def __str__(self):
        return f"{self.platform.capitalize()} by @{self.author_username}"


class ProductView(models.Model):
    """Track product views for analytics and recommendations"""
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='view_records')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    session_key = models.CharField(max_length=100, blank=True, help_text="For anonymous users")
    viewed_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-viewed_at']
        indexes = [
            models.Index(fields=['product', '-viewed_at']),
            models.Index(fields=['user', '-viewed_at']),
        ]
    
    def __str__(self):
        return f"{self.product.name} viewed at {self.viewed_at}"


class NewsletterSubscriber(models.Model):
    """Newsletter email subscriptions"""
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True, help_text="Subscribed and receiving emails")
    subscribed_at = models.DateTimeField(auto_now_add=True)
    unsubscribed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-subscribed_at']
        verbose_name = 'Newsletter Subscriber'
        verbose_name_plural = 'Newsletter Subscribers'
    
    def __str__(self):
        return self.email

