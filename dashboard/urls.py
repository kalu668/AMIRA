from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/analytics/', views.analytics, name='analytics'),
    path('dashboard/orders/', views.order_management, name='order_management'),
    path('dashboard/profile/', views.user_profile, name='user_profile'),
    path('dashboard/notifications/', views.notifications_center, name='notifications'),
    path('dashboard/export/', views.export_data, name='export_data'),
    path('dashboard/customers/', views.customer_list, name='customer_list'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('faq/', views.faq, name='faq'),
    path('terms/', views.terms, name='terms'),
    path('privacy/', views.privacy, name='privacy'),
    path('partners/', views.partners, name='partners'),
    path('stores/', views.stores, name='stores'),
    path('certificate/', views.certificate, name='certificate'),
]