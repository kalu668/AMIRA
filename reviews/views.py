from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Review, SocialMediaPost


def reviews_list(request):
    """Display all approved reviews"""
    reviews = Review.objects.filter(is_approved=True).order_by('-created_at')
    return render(request, 'reviews/list.html', {'reviews': reviews})


def reviews_popup_data(request):
    """Get featured reviews for popup display (AJAX)"""
    reviews = Review.objects.filter(
        is_approved=True, 
        is_featured=True
    )[:10]
    
    # Serialize reviews with image URLs
    reviews_data = []
    for review in reviews:
        review_dict = {
            'customer_name': review.customer_name,
            'customer_location': review.customer_location,
            'rating': review.rating,
            'content': review.content,
            'customer_image': review.customer_image.url if review.customer_image else None
        }
        reviews_data.append(review_dict)
    
    return JsonResponse({'reviews': reviews_data})


@login_required
def submit_review(request):
    """Submit a new review"""
    if request.method == 'POST':
        rating = request.POST.get('rating', 5)
        title = request.POST.get('title', '').strip()
        content = request.POST.get('content', '').strip()
        
        if not content:
            messages.error(request, 'Please write your review.')
            return redirect('reviews:list')
        
        Review.objects.create(
            user=request.user,
            customer_name=request.user.full_name,
            rating=int(rating),
            title=title,
            content=content,
            is_approved=False  # Requires admin approval
        )
        
        messages.success(request, 'Thank you! Your review will be published after approval.')
        return redirect('reviews:list')
    
    return render(request, 'reviews/submit.html')


def social_media(request):
    """Display social media posts/videos"""
    posts = SocialMediaPost.objects.filter(is_active=True)
    return render(request, 'reviews/social_media.html', {'posts': posts})

