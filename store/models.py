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
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    
    # Gold specifications
    karat = models.CharField(max_length=10, choices=GOLD_KARAT_CHOICES, default='22k')
    weight_grams = models.DecimalField(max_digits=10, decimal_places=2, help_text="Weight in grams")
    
    # Pricing
    price = models.DecimalField(max_digits=12, decimal_places=2)
    discount_price = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    
    # Images
    image = models.ImageField(upload_to='products/')
    image_2 = models.ImageField(upload_to='products/', blank=True, null=True)
    image_3 = models.ImageField(upload_to='products/', blank=True, null=True)
    image_4 = models.ImageField(upload_to='products/', blank=True, null=True)
    video = models.FileField(upload_to='products/videos/', blank=True, null=True)
    
    # Status
    availability = models.CharField(max_length=20, choices=AVAILABILITY_CHOICES, default='in_stock')
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    
    # Stats
    views = models.PositiveIntegerField(default=0)
    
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
        ('cod', 'Cash on Delivery'),
        ('bank_transfer', 'Bank Transfer'),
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
        
        # Set final payment due date if using deposit plan
        if self.payment_plan == 'deposit' and not self.final_payment_due_date:
            from datetime import timedelta
            self.final_payment_due_date = self.created_at + timedelta(days=7)
        
        super().save(*args, **kwargs)
    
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
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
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

