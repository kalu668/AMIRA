from django.urls import path
from . import views
from .api_views import live_activities_api, gold_price_api, newsletter_signup

app_name = 'shop'

urlpatterns = [
    # API Endpoints
    path('api/live-activities/', live_activities_api, name='live_activities_api'),
    path('api/gold-price/', gold_price_api, name='gold_price_api'),
    path('api/newsletter-signup/', newsletter_signup, name='newsletter_signup'),
    
    # Store Pages
    path('', views.product_list, name='product_list'),
    path('category/<slug:slug>/', views.category_detail, name='category_detail'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('wishlist/', views.wishlist_view, name='wishlist'),
    path('wishlist/add/<uuid:product_id>/', views.add_to_wishlist, name='add_to_wishlist'),
    path('wishlist/remove/<uuid:product_id>/', views.remove_from_wishlist, name='remove_from_wishlist'),
    path('inquiry/<uuid:product_id>/', views.product_inquiry, name='product_inquiry'),
    
    # Cart
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<uuid:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/update/<int:item_id>/', views.update_cart_item, name='update_cart_item'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/count/', views.cart_count, name='cart_count'),
    path('payment-details/', views.payment_details, name='payment_details'),
    
    # Checkout & Orders
    path('checkout/', views.checkout, name='checkout'),
    path('orders/', views.order_history, name='order_history'),
    path('orders/<uuid:order_id>/', views.order_detail, name='order_detail'),
]
