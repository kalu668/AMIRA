from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Review, SocialMediaVideo


def reviews_list(request):
    """Display all approved reviews"""
    reviews = Review.objects.filter(is_approved=True).order_by('-created_at')
    return render(request, 'reviews/list.html', {'reviews': reviews})


def reviews_popup_data(request):
    """Get featured reviews for popup display (AJAX)"""
    reviews_queryset = Review.objects.filter(
        is_approved=True, 
        is_featured=True
    ).order_by('?')[:50]  # Random 50 reviews for maximum variety
    
    reviews_list = []
    for review in reviews_queryset:
        review_data = {
            'customer_name': review.customer_name,
            'customer_location': review.customer_location or '',
            'country_code': review.country_code or '',
            'rating': review.rating,
            'content': review.content,
            'customer_image': review.customer_image.url if review.customer_image else (review.customer_image_url or '')
        }
        reviews_list.append(review_data)
    
    return JsonResponse({'reviews': reviews_list})


@login_required
def submit_review(request):
    """Submit a new review"""
    if request.method == 'POST':
        rating = request.POST.get('rating', 5)
        title = request.POST.get('title', '').strip()
        content = request.POST.get('content', '').strip()
        
        if not content:
            messages.error(request, 'Please write your review.')
            return redirect('reviews:review_list')
        
        Review.objects.create(
            user=request.user,
            customer_name=request.user.full_name,
            rating=int(rating),
            title=title,
            content=content,
            is_approved=False  # Requires admin approval
        )
        
        messages.success(request, 'Thank you! Your review will be published after approval.')
        return redirect('reviews:review_list')
    
    return render(request, 'reviews/submit.html')


def social_media(request):
    """Display social media videos from TikTok, Instagram, etc."""
    posts = SocialMediaVideo.objects.filter(is_active=True)
    return render(request, 'reviews/social_media.html', {'posts': posts})

