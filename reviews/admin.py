from django.contrib import admin
from .models import Review, SocialMediaVideo


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('customer_name', 'rating', 'product', 'is_approved', 'is_featured', 'show_on_homepage', 'created_at')
    list_filter = ('rating', 'is_approved', 'is_featured', 'show_on_homepage')
    search_fields = ('customer_name', 'content', 'title')
    list_editable = ('is_approved', 'is_featured', 'show_on_homepage')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Customer', {'fields': ('user', 'customer_name', 'customer_image', 'customer_image_url', 'customer_location', 'country_code')}),
        ('Review', {'fields': ('product', 'rating', 'title', 'content')}),
        ('Media', {'fields': ('image', 'video_url')}),
        ('Status', {'fields': ('is_approved', 'is_featured', 'show_on_homepage')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )


@admin.register(SocialMediaVideo)
class SocialMediaVideoAdmin(admin.ModelAdmin):
    list_display = ('title', 'platform', 'is_active', 'order', 'created_at')
    list_filter = ('platform', 'is_active')
    search_fields = ('title',)
    list_editable = ('is_active', 'order')
    
    fieldsets = (
        ('Video Info', {
            'fields': ('platform', 'title', 'video_url'),
            'description': 'Just paste the TikTok or Instagram URL directly - no need to download!'
        }),
        ('Display', {'fields': ('thumbnail', 'is_active', 'order')}),
    )

