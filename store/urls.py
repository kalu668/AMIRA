"""
Store URL Configuration
Well-organized URL patterns grouped by functionality.
"""
from django.urls import path
from .views_refactored import (
    # Product views
    ProductListView,
    CategoryDetailView,
    ProductDetailView,
    
    # Wishlist views
    WishlistView,
    AddToWishlistView,
    RemoveFromWishlistView,
    
    # Cart views
    CartView,
    AddToCartView,
    UpdateCartItemView,
    RemoveFromCartView,
    CartCountView,
    
    # Checkout & Order views
    CheckoutView,
    OrderHistoryView,
    OrderDetailView,
    PaymentDetailsView,
    
    # Inquiry views
    ProductInquiryView,
)
from .api_views import live_activities_api, gold_price_api, newsletter_signup
from .payment_webhook import nowpayments_webhook, check_payment_status

app_name = 'shop'

urlpatterns = [
    # -------------------------------------------------------------------------
    # API ENDPOINTS
    # -------------------------------------------------------------------------
    path('api/live-activities/', live_activities_api, name='live_activities_api'),
    path('api/gold-price/', gold_price_api, name='gold_price_api'),
    path('api/newsletter-signup/', newsletter_signup, name='newsletter_signup'),
    
    # -------------------------------------------------------------------------
    # PAYMENT WEBHOOKS
    # -------------------------------------------------------------------------
    path('payments/nowpayments/callback/', nowpayments_webhook, name='nowpayments_webhook'),
    path('payments/check-status/<uuid:order_id>/', check_payment_status, name='check_payment_status'),
    
    # -------------------------------------------------------------------------
    # PRODUCT PAGES
    # -------------------------------------------------------------------------
    path('', ProductListView.as_view(), name='product_list'),
    path('category/<slug:slug>/', CategoryDetailView.as_view(), name='category_detail'),
    path('product/<slug:slug>/', ProductDetailView.as_view(), name='product_detail'),
    path('inquiry/<uuid:product_id>/', ProductInquiryView.as_view(), name='product_inquiry'),
    
    # -------------------------------------------------------------------------
    # WISHLIST
    # -------------------------------------------------------------------------
    path('wishlist/', WishlistView.as_view(), name='wishlist'),
    path('wishlist/add/<uuid:product_id>/', AddToWishlistView.as_view(), name='add_to_wishlist'),
    path('wishlist/remove/<uuid:product_id>/', RemoveFromWishlistView.as_view(), name='remove_from_wishlist'),
    
    # -------------------------------------------------------------------------
    # SHOPPING CART
    # -------------------------------------------------------------------------
    path('cart/', CartView.as_view(), name='cart'),
    path('cart/add/<uuid:product_id>/', AddToCartView.as_view(), name='add_to_cart'),
    path('cart/update/<int:item_id>/', UpdateCartItemView.as_view(), name='update_cart_item'),
    path('cart/remove/<int:item_id>/', RemoveFromCartView.as_view(), name='remove_from_cart'),
    path('cart/count/', CartCountView.as_view(), name='cart_count'),
    
    # -------------------------------------------------------------------------
    # CHECKOUT & ORDERS
    # -------------------------------------------------------------------------
    path('checkout/', CheckoutView.as_view(), name='checkout'),
    path('payment-details/', PaymentDetailsView.as_view(), name='payment_details'),
    path('orders/', OrderHistoryView.as_view(), name='order_history'),
    path('orders/<uuid:order_id>/', OrderDetailView.as_view(), name='order_detail'),
]
