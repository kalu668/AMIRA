from django.urls import path
from . import views

app_name = 'reviews'

urlpatterns = [
    path('', views.reviews_list, name='review_list'),
    path('popup/', views.reviews_popup_data, name='popup_data'),
    path('submit/', views.submit_review, name='submit_review'),
    path('social/', views.social_media, name='social_media'),
]
