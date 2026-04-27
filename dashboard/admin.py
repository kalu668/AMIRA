from django.contrib import admin
from .models import SiteSettings, FAQ, TawkSettings, LandingPageVideo, StoreVideo, Partner, StoreLocation, CryptoWallet


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Basic', {'fields': ('site_name', 'tagline', 'logo', 'favicon')}),
        ('Contact', {'fields': ('email', 'phone', 'whatsapp', 'address')}),
        ('Social Media', {'fields': ('facebook_url', 'instagram_url', 'tiktok_url', 'twitter_url', 'youtube_url')}),
        ('SEO', {'fields': ('meta_description', 'meta_keywords')}),
        ('Features', {'fields': ('show_reviews_popup', 'popup_interval_seconds')}),
    )
    
    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(TawkSettings)
class TawkSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Widget Configuration', {'fields': ('widget_id', 'property_id', 'is_enabled')}),
        ('Display Settings', {'fields': ('show_on_mobile', 'offline_message')}),
        ('Info', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
    readonly_fields = ('created_at', 'updated_at')
    
    def has_add_permission(self, request):
        return not TawkSettings.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('question', 'answer')


@admin.register(LandingPageVideo)
class LandingPageVideoAdmin(admin.ModelAdmin):
    list_display = ('title', 'video_platform', 'order', 'is_active', 'created_at')
    list_editable = ('order', 'is_active')
    search_fields = ('title', 'description')
    readonly_fields = ('created_at', 'updated_at', 'embed_preview')
    fieldsets = (
        ('Video Info', {'fields': ('title', 'description')}),
        ('Media', {
            'fields': ('video_url', 'thumbnail'),
            'description': 'Paste YouTube or Vimeo URL. Examples: https://www.youtube.com/watch?v=VIDEO_ID or https://vimeo.com/123456789'
        }),
        ('Preview', {'fields': ('embed_preview',)}),
        ('Display', {'fields': ('order', 'is_active')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
    
    def video_platform(self, obj):
        if 'youtube' in obj.video_url.lower() or 'youtu.be' in obj.video_url.lower():
            return '🔴 YouTube'
        elif 'vimeo' in obj.video_url.lower():
            return '🔵 Vimeo'
        return '🎬 Video'
    video_platform.short_description = 'Platform'
    
    def embed_preview(self, obj):
        if obj.pk:
            embed_url = obj.get_embed_url()
            return f'<iframe width="320" height="180" src="{embed_url}" frameborder="0" allowfullscreen></iframe>'
        return 'Save to see preview'
    embed_preview.short_description = 'Preview'
    embed_preview.allow_tags = True
    
    from django.utils.html import format_html
    def embed_preview(self, obj):
        if obj.pk:
            embed_url = obj.get_embed_url()
            return format_html('<iframe width="320" height="180" src="{}" frameborder="0" allowfullscreen></iframe>', embed_url)
        return 'Save to see preview'
    embed_preview.short_description = 'Preview'


@admin.register(StoreVideo)
class StoreVideoAdmin(admin.ModelAdmin):
    list_display = ('title', 'featured', 'order', 'is_active', 'created_at')
    list_editable = ('featured', 'order', 'is_active')
    list_filter = ('featured', 'is_active', 'created_at')
    search_fields = ('title', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Video Info', {'fields': ('title', 'description')}),
        ('Media', {'fields': ('video_url', 'thumbnail')}),
        ('Display', {'fields': ('featured', 'order', 'is_active')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )


@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'is_active', 'order', 'created_at')
    list_editable = ('is_active', 'order')
    list_filter = ('category', 'is_active', 'created_at')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Partner Info', {'fields': ('category', 'name', 'description')}),
        ('Media & Links', {'fields': ('logo', 'website_url')}),
        ('Display', {'fields': ('is_active', 'order')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )


@admin.register(StoreLocation)
class StoreLocationAdmin(admin.ModelAdmin):
    list_display = ('city', 'country', 'venue', 'is_active', 'order', 'created_at')
    list_editable = ('is_active', 'order')
    list_filter = ('country', 'is_active', 'created_at')
    search_fields = ('city', 'venue', 'address')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Location Info', {'fields': ('city', 'country', 'venue', 'address')}),
        ('Contact', {'fields': ('phone', 'email')}),
        ('Hours', {'fields': ('opening_time', 'closing_time')}),
        ('Map', {'fields': ('latitude', 'longitude', 'google_maps_url')}),
        ('Display', {'fields': ('is_active', 'order')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )


@admin.register(CryptoWallet)
class CryptoWalletAdmin(admin.ModelAdmin):
    list_display = ('crypto_type', 'wallet_address_short', 'network', 'is_active', 'display_order')
    list_editable = ('is_active', 'display_order')
    list_filter = ('crypto_type', 'is_active')
    search_fields = ('wallet_address', 'network')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Cryptocurrency', {'fields': ('crypto_type', 'network')}),
        ('Wallet Info', {'fields': ('wallet_address', 'qr_code')}),
        ('Display', {'fields': ('is_active', 'display_order')}),
        ('Notes', {'fields': ('notes',)}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
    
    def wallet_address_short(self, obj):
        return f"{obj.wallet_address[:15]}...{obj.wallet_address[-10:]}" if len(obj.wallet_address) > 25 else obj.wallet_address
    wallet_address_short.short_description = 'Wallet Address'
