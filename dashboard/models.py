from django.db import models
from django.conf import settings


class SiteSettings(models.Model):
    """Site-wide settings manageable from admin"""
    
    site_name = models.CharField(max_length=255, default='Amira Jewelers')
    tagline = models.CharField(max_length=500, default='Premium Gold Jewelry')
    logo = models.ImageField(upload_to='site/', blank=True, null=True)
    favicon = models.ImageField(upload_to='site/', blank=True, null=True)
    
    # Contact
    email = models.EmailField(default='support@amiragold.trade')
    phone = models.CharField(max_length=50, blank=True)
    whatsapp = models.CharField(max_length=50, blank=True)
    address = models.TextField(blank=True)
    
    # Social Media
    facebook_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    tiktok_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    
    # SEO
    meta_description = models.TextField(blank=True)
    meta_keywords = models.CharField(max_length=500, blank=True)
    
    # Features
    show_reviews_popup = models.BooleanField(default=True)
    popup_interval_seconds = models.IntegerField(default=30)
    
    class Meta:
        verbose_name = 'Site Settings'
        verbose_name_plural = 'Site Settings'
    
    def __str__(self):
        return self.site_name
    
    def save(self, *args, **kwargs):
        # Ensure only one instance exists
        self.pk = 1
        super().save(*args, **kwargs)
    
    @classmethod
    def get_settings(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj


class FAQ(models.Model):
    """Frequently Asked Questions"""
    
    question = models.CharField(max_length=500)
    answer = models.TextField()
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = 'FAQ'
        verbose_name_plural = 'FAQs'
        ordering = ['order']
    
    def __str__(self):
        return self.question


class TawkSettings(models.Model):
    """Tawk.to chat widget configuration"""
    
    widget_id = models.CharField(
        max_length=255,
        blank=True,
        help_text="Tawk.to widget ID (found in Tawk account settings)"
    )
    property_id = models.CharField(
        max_length=255,
        blank=True,
        help_text="Tawk.to property ID (found in Tawk account settings)"
    )
    is_enabled = models.BooleanField(
        default=True,
        help_text="Enable/disable Tawk widget on all pages"
    )
    show_on_mobile = models.BooleanField(
        default=True,
        help_text="Display widget on mobile devices"
    )
    offline_message = models.TextField(
        blank=True,
        help_text="Message to show when all agents are offline"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Tawk.to Settings'
        verbose_name_plural = 'Tawk.to Settings'
    
    def __str__(self):
        return 'Tawk.to Widget Settings'
    
    def save(self, *args, **kwargs):
        # Ensure only one instance exists
        self.pk = 1
        super().save(*args, **kwargs)
    
    @classmethod
    def get_settings(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj


class LandingPageVideo(models.Model):
    """Videos to showcase on landing/homepage"""
    
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    video_url = models.URLField(help_text="YouTube or Vimeo URL (e.g., https://www.youtube.com/watch?v=VIDEO_ID)")
    thumbnail = models.ImageField(upload_to='landing/videos/', blank=True, null=True)
    order = models.PositiveIntegerField(default=0, help_text="Display order")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Landing Page Video'
        verbose_name_plural = 'Landing Page Videos'
        ordering = ['order']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        # Validate URL
        if not self._is_valid_video_url(self.video_url):
            raise ValueError('Please provide a valid YouTube or Vimeo URL')
        super().save(*args, **kwargs)
    
    @staticmethod
    def _is_valid_video_url(url):
        """Validate video URL is from trusted platforms"""
        valid_domains = ['youtube.com', 'youtu.be', 'vimeo.com']
        return any(domain in url.lower() for domain in valid_domains)
    
    def get_embed_url(self):
        """Convert video URL to embeddable URL"""
        import re
        url = self.video_url
        
        # YouTube: youtube.com/watch?v=ID or youtu.be/ID
        youtube_patterns = [
            r'youtube\.com/watch\?v=([a-zA-Z0-9_-]+)',
            r'youtube\.com/embed/([a-zA-Z0-9_-]+)',
            r'youtu\.be/([a-zA-Z0-9_-]+)',
        ]
        for pattern in youtube_patterns:
            match = re.search(pattern, url)
            if match:
                video_id = match.group(1)
                return f'https://www.youtube.com/embed/{video_id}?autoplay=0&rel=0'
        
        # Vimeo: vimeo.com/ID
        vimeo_match = re.search(r'vimeo\.com/(\d+)', url)
        if vimeo_match:
            video_id = vimeo_match.group(1)
            return f'https://player.vimeo.com/video/{video_id}'
        
        return url
    
    def get_thumbnail_url(self):
        """Get video thumbnail URL"""
        import re
        if self.thumbnail:
            return self.thumbnail.url
        
        # Auto-generate YouTube thumbnail
        youtube_patterns = [
            r'youtube\.com/watch\?v=([a-zA-Z0-9_-]+)',
            r'youtube\.com/embed/([a-zA-Z0-9_-]+)',
            r'youtu\.be/([a-zA-Z0-9_-]+)',
        ]
        for pattern in youtube_patterns:
            match = re.search(pattern, self.video_url)
            if match:
                video_id = match.group(1)
                return f'https://img.youtube.com/vi/{video_id}/hqdefault.jpg'
        
        return None


class StoreVideo(models.Model):
    """Videos for product store showcase"""
    
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    video_url = models.URLField(help_text="YouTube or Vimeo URL")
    thumbnail = models.ImageField(upload_to='store/videos/', blank=True, null=True)
    featured = models.BooleanField(default=False, help_text="Feature on store homepage")
    order = models.PositiveIntegerField(default=0, help_text="Display order")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Store Video'
        verbose_name_plural = 'Store Videos'
        ordering = ['-featured', 'order']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        # Validate URL
        if not self._is_valid_video_url(self.video_url):
            raise ValueError('Please provide a valid YouTube or Vimeo URL')
        super().save(*args, **kwargs)
    
    @staticmethod
    def _is_valid_video_url(url):
        """Validate video URL is from trusted platforms"""
        valid_domains = ['youtube.com', 'youtu.be', 'vimeo.com']
        return any(domain in url.lower() for domain in valid_domains)
    
    def get_embed_url(self):
        """Convert video URL to embeddable URL"""
        import re
        url = self.video_url
        
        # YouTube patterns
        youtube_patterns = [
            r'youtube\.com/watch\?v=([a-zA-Z0-9_-]+)',
            r'youtube\.com/embed/([a-zA-Z0-9_-]+)',
            r'youtu\.be/([a-zA-Z0-9_-]+)',
        ]
        for pattern in youtube_patterns:
            match = re.search(pattern, url)
            if match:
                video_id = match.group(1)
                return f'https://www.youtube.com/embed/{video_id}?autoplay=0&rel=0'
        
        # Vimeo
        vimeo_match = re.search(r'vimeo\.com/(\d+)', url)
        if vimeo_match:
            video_id = vimeo_match.group(1)
            return f'https://player.vimeo.com/video/{video_id}'
        
        return url

class Partner(models.Model):
    """Payment partners, delivery companies, and crypto apps"""
    
    CATEGORY_CHOICES = [
        ('delivery', 'Delivery/Shipping'),
        ('payment', 'Payment Method'),
        ('crypto', 'Cryptocurrency'),
        ('insurance', 'Insurance'),
        ('other', 'Other'),
    ]
    
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    logo = models.ImageField(upload_to='partners/')
    website_url = models.URLField(blank=True)
    
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0, help_text="Lower number = shows first")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Partner'
        verbose_name_plural = 'Partners'
        ordering = ['category', 'order', 'name']
    
    def __str__(self):
        return f"{self.name} ({self.get_category_display()})"

class StoreLocation(models.Model):
    """Physical store locations"""
    
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    venue = models.CharField(max_length=255)
    address = models.TextField()
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    
    # Hours (optional)
    opening_time = models.TimeField(blank=True, null=True)
    closing_time = models.TimeField(blank=True, null=True)
    
    # Map coordinates
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    google_maps_url = models.URLField(blank=True)
    
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0, help_text="Lower number = shows first")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Store Location'
        verbose_name_plural = 'Store Locations'
        ordering = ['order', 'country', 'city']
    
    def __str__(self):
        return f"{self.city}, {self.country} - {self.venue}"


class CryptoWallet(models.Model):
    """Cryptocurrency wallet addresses for payments"""
    
    CRYPTO_CHOICES = [
        ('BTC', 'Bitcoin (BTC)'),
        ('ETH', 'Ethereum (ETH)'),
        ('USDT', 'Tether (USDT)'),
        ('USDC', 'USD Coin (USDC)'),
        ('BNB', 'Binance Coin (BNB)'),
        ('LTC', 'Litecoin (LTC)'),
        ('XRP', 'Ripple (XRP)'),
    ]
    
    crypto_type = models.CharField(max_length=10, choices=CRYPTO_CHOICES, unique=True)
    wallet_address = models.CharField(max_length=255, help_text="Crypto wallet address")
    qr_code = models.ImageField(upload_to='crypto/qr_codes/', blank=True, null=True, help_text="QR code for wallet")
    network = models.CharField(max_length=100, blank=True, help_text="Network (e.g., ERC-20, BEP-20, TRC-20)")
    is_active = models.BooleanField(default=True)
    display_order = models.IntegerField(default=0)
    notes = models.TextField(blank=True, help_text="Internal notes or instructions")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Crypto Wallet'
        verbose_name_plural = 'Crypto Wallets'
        ordering = ['display_order', 'crypto_type']
    
    def __str__(self):
        return f"{self.get_crypto_type_display()} - {self.wallet_address[:20]}..."

