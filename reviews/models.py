from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
from store.models import Product


def validate_video_url(url):
    """Validate that URL is from a trusted video platform"""
    if not url:
        return
    
    trusted_domains = [
        'youtube.com', 'youtu.be',
        'vimeo.com',
        'tiktok.com', 'instagram.com',
        'facebook.com',
        'twitter.com', 'x.com',
        'dailymotion.com'
    ]
    
    url_lower = url.lower()
    if not any(domain in url_lower for domain in trusted_domains):
        raise ValidationError(
            'Please provide a valid video URL from YouTube, Vimeo, TikTok, Instagram, or another trusted platform.'
        )


class Review(models.Model):
    """Customer reviews - displayed as popups"""
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True, blank=True, related_name='reviews')
    
    # Customer info (can be manually entered by admin)
    customer_name = models.CharField(max_length=255)
    customer_image = models.ImageField(upload_to='reviews/', blank=True, null=True)
    customer_image_url = models.URLField(blank=True, null=True, help_text="Avatar image URL from gravatar or similar")
    customer_location = models.CharField(max_length=100, blank=True)
    country_code = models.CharField(max_length=2, blank=True, help_text="ISO 2-letter country code for flag emoji")
    
    # Review content
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)], default=5)
    title = models.CharField(max_length=255, blank=True)
    content = models.TextField()
    
    # Media
    image = models.ImageField(upload_to='reviews/photos/', blank=True, null=True)
    video_url = models.URLField(blank=True, help_text="YouTube or social media video URL", validators=[validate_video_url])
    
    # Status
    is_approved = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False, help_text="Show in popup rotation")
    show_on_homepage = models.BooleanField(default=False)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Review'
        verbose_name_plural = 'Reviews'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.customer_name} - {self.rating} stars"


class SocialMediaVideo(models.Model):
    """Social media videos from Amira's accounts (TikTok, Instagram, YouTube)"""
    
    PLATFORM_CHOICES = [
        ('tiktok', 'TikTok'),
        ('instagram', 'Instagram'),
        ('facebook', 'Facebook'),
        ('youtube', 'YouTube'),
        ('twitter', 'Twitter/X'),
    ]
    
    platform = models.CharField(max_length=20, choices=PLATFORM_CHOICES, default='tiktok')
    title = models.CharField(max_length=255, help_text="Short description of the video")
    video_url = models.URLField(help_text="Paste the TikTok/Instagram URL. Example: https://www.tiktok.com/@username/video/123456", validators=[validate_video_url])
    thumbnail = models.ImageField(upload_to='social/', blank=True, null=True, help_text="Optional thumbnail image")
    
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0, help_text="Lower number = shows first")
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Social Media Video'
        verbose_name_plural = 'Social Media Videos'
        ordering = ['order', '-created_at']
        db_table = 'reviews_socialmediavideo'
    
    def __str__(self):
        return f"{self.platform}: {self.title}"
    
    @property
    def embed_url(self):
        """Convert regular URL to embed URL"""
        url = self.video_url
        
        # TikTok: convert to embed format
        if 'tiktok.com' in url and '/video/' in url:
            # Extract video ID and create embed URL
            video_id = url.split('/video/')[-1].split('?')[0]
            return f"https://www.tiktok.com/embed/v2/{video_id}"
        
        # Instagram: convert to embed format
        if 'instagram.com' in url:
            if '/reel/' in url or '/p/' in url:
                clean_url = url.split('?')[0]
                if not clean_url.endswith('/'):
                    clean_url += '/'
                return f"{clean_url}embed"
        
        # YouTube: convert to embed format
        if 'youtube.com/watch' in url:
            video_id = url.split('v=')[-1].split('&')[0]
            return f"https://www.youtube.com/embed/{video_id}"
        if 'youtu.be/' in url:
            video_id = url.split('youtu.be/')[-1].split('?')[0]
            return f"https://www.youtube.com/embed/{video_id}"
        
        return url

