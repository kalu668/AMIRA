from django.urls import path
from . import views
from . import api_views

app_name = 'dashboard'

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('faq/', views.faq, name='faq'),
    path('terms/', views.terms, name='terms'),
    path('privacy/', views.privacy, name='privacy'),
    path('partners/', views.partners, name='partners'),
    path('stores/', views.stores, name='stores'),
    path('certificate/', views.certificate, name='certificate'),
    
    # API endpoints
    path('api/random-media/', api_views.get_random_media, name='api_random_media'),
]