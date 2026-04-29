from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.home, name='home'),
    path('home/', views.dashboard, name='dashboard'),
    path('home/analytics/', views.analytics, name='analytics'),
    path('home/orders/', views.order_management, name='order_management'),
    path('home/profile/', views.user_profile, name='user_profile'),
    path('home/notifications/', views.notifications_center, name='notifications'),
    path('home/export/', views.export_data, name='export_data'),
    path('home/customers/', views.customer_list, name='customer_list'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('faq/', views.faq, name='faq'),
    path('terms/', views.terms, name='terms'),
    path('privacy/', views.privacy, name='privacy'),
    path('partners/', views.partners, name='partners'),
    path('stores/', views.stores, name='stores'),
    path('certificate/', views.certificate, name='certificate'),
    path('tiktok/', views.tiktok, name='tiktok'),
    path('tiktok/thumbnail/<str:video_id>/', views.tiktok_thumbnail, name='tiktok_thumbnail'),
]