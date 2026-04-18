from django.contrib import admin
from .models import Category, Product, Wishlist, ProductInquiry, Cart, CartItem, Order, OrderItem, ProductImage


class ProductImageInline(admin.TabularInline):
    """Inline admin for product gallery images"""
    model = ProductImage
    extra = 5
    fields = ('image', 'variation_type', 'is_primary', 'alt_text', 'order')
    ordering = ['order']


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active', 'order', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('order', 'is_active')


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'karat', 'weight_grams', 'price', 'availability', 'is_featured', 'is_active', 'views')
    list_filter = ('category', 'karat', 'availability', 'is_featured', 'is_active')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('is_featured', 'is_active', 'availability')
    readonly_fields = ('views', 'created_at', 'updated_at')
    inlines = [ProductImageInline]
    
    fieldsets = (
        ('Basic Info', {'fields': ('name', 'slug', 'category', 'description')}),
        ('Gold Specifications', {'fields': ('karat', 'weight_grams')}),
        ('Pricing', {'fields': ('price', 'discount_price')}),
        ('Legacy Images', {'fields': ('image', 'image_2', 'image_3', 'image_4', 'video'), 'description': 'Use the Gallery section below for additional images'}),
        ('Status', {'fields': ('availability', 'is_featured', 'is_active')}),
        ('Stats', {'fields': ('views',), 'classes': ('collapse',)}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ('product', 'variation_type', 'is_primary', 'order', 'uploaded_at')
    list_filter = ('variation_type', 'is_primary', 'uploaded_at')
    search_fields = ('product__name', 'alt_text')
    list_editable = ('is_primary', 'order')
    readonly_fields = ('uploaded_at', 'updated_at')
    fieldsets = (
        ('Image Info', {'fields': ('product', 'image')}),
        ('Metadata', {'fields': ('variation_type', 'alt_text')}),
        ('Display', {'fields': ('is_primary', 'order')}),
        ('Timestamps', {'fields': ('uploaded_at', 'updated_at'), 'classes': ('collapse',)}),
    )


@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__email', 'product__name')


@admin.register(ProductInquiry)
class ProductInquiryAdmin(admin.ModelAdmin):
    list_display = ('product', 'name', 'email', 'phone', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'email', 'product__name', 'message')
    list_editable = ('status',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Inquiry Info', {'fields': ('product', 'status')}),
        ('Customer', {'fields': ('user', 'name', 'email', 'phone')}),
        ('Message', {'fields': ('message',)}),
        ('Admin', {'fields': ('admin_notes',)}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    readonly_fields = ('product', 'product_name', 'product_karat', 'product_weight', 'price', 'quantity', 'subtotal')
    extra = 0
    can_delete = False


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'user', 'shipping_name', 'total', 'payment_method', 'status', 'created_at')
    list_filter = ('status', 'payment_method', 'created_at')
    search_fields = ('order_number', 'user__email', 'shipping_name', 'shipping_email', 'shipping_phone')
    list_editable = ('status',)
    readonly_fields = ('order_number', 'user', 'subtotal', 'total', 'created_at', 'updated_at')
    inlines = [OrderItemInline]
    
    fieldsets = (
        ('Order Info', {'fields': ('order_number', 'user', 'status')}),
        ('Shipping', {'fields': ('shipping_name', 'shipping_phone', 'shipping_email', 'shipping_address', 'shipping_city', 'shipping_country')}),
        ('Payment', {'fields': ('payment_method',)}),
        ('Totals', {'fields': ('subtotal', 'shipping_cost', 'total')}),
        ('Notes', {'fields': ('notes', 'admin_notes')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('user', 'total_items', 'total_price', 'updated_at')
    search_fields = ('user__email',)


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('cart', 'product', 'quantity', 'subtotal', 'added_at')
    list_filter = ('added_at',)
    search_fields = ('cart__user__email', 'product__name')
