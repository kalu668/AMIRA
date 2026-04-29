from django.http import JsonResponse
from django.views.decorators.cache import cache_page
from django.views.decorators.csrf import csrf_exempt
from django_ratelimit.decorators import ratelimit
from .live_activity import LiveActivity, StockAlert
from .gold_price_api import get_current_gold_price, get_gold_price_trend
import random
import re


@cache_page(30)  # Cache for 30 seconds
def live_activities_api(request):
    """API endpoint for live activities feed"""
    
    # Get recent activities
    activities = LiveActivity.get_recent_activities(limit=10)
    
    # Get stock alerts
    stock_alerts = StockAlert.get_active_alerts(limit=3)
    
    # Combine activities
    activity_list = []
    
    for activity in activities:
        activity_list.append({
            'activity_type': activity.activity_type,
            'customer_name': activity.customer_name,
            'product_name': activity.product_name,
            'product_id': str(activity.product_id) if activity.product_id else None,
            'location': activity.location,
            'created_at': activity.created_at.isoformat(),
            'is_real': activity.is_real,
        })
    
    for alert in stock_alerts:
        activity_list.append({
            'activity_type': 'stock_alert',
            'product_name': alert.product.name,
            'product_id': str(alert.product.id),
            'stock_level': alert.stock_level,
            'created_at': alert.created_at.isoformat(),
            'is_real': True,
        })
    
    # Simulate current viewers (random 5-50)
    current_viewers = random.randint(5, 50)
    
    return JsonResponse({
        'activities': activity_list,
        'current_viewers': current_viewers,
        'status': 'success'
    })


@cache_page(300)  # Cache for 5 minutes
def gold_price_api(request):
    """API endpoint for live gold prices"""
    try:
        price_data = get_current_gold_price()
        trend_data = get_gold_price_trend()
        
        return JsonResponse({
            'status': 'success',
            'data': {
                **price_data,
                'trend': trend_data
            }
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': str(e)
        }, status=500)


@csrf_exempt
@ratelimit(key='ip', rate='10/h', method='POST')  # 10 signups per hour per IP
def newsletter_signup(request):
    """API endpoint for newsletter signup with anti-spam protection"""
    if request.method == 'POST':
        import json
        from django.core.mail import send_mail
        from django.conf import settings
        from .models import NewsletterSubscriber
        try:
            data = json.loads(request.body)
            email = data.get('email', '').strip().lower()
            name = data.get('name', '').strip()
            
            # Anti-spam: Check honeypot
            honeypot = data.get('website', '') or data.get('url', '') or data.get('company', '')
            if honeypot:
                # Silently fail for bots
                return JsonResponse({
                    'status': 'success',
                    'message': 'Thank you for subscribing!'
                })
            
            if not email:
                return JsonResponse({
                    'status': 'error',
                    'message': 'Email is required'
                }, status=400)
            
            # Validate email format
            email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            if not re.match(email_pattern, email):
                return JsonResponse({
                    'status': 'error',
                    'message': 'Please enter a valid email address'
                }, status=400)
            
            # Block disposable email domains
            disposable_domains = [
                'tempmail.com', 'guerrillamail.com', '10minutemail.com', 
                'throwaway.email', 'mailinator.com', 'yopmail.com',
                'fakeinbox.com', 'trashmail.com', 'getairmail.com'
            ]
            domain = email.split('@')[-1] if '@' in email else ''
            if domain in disposable_domains:
                return JsonResponse({
                    'status': 'error',
                    'message': 'Please use a valid email address'
                }, status=400)
            
            # Create or update subscriber
            subscriber, created = NewsletterSubscriber.objects.get_or_create(
                email=email,
                defaults={'name': name, 'is_active': True}
            )
            
            if not created:
                if not subscriber.is_active:
                    # Reactivate subscription
                    subscriber.is_active = True
                    subscriber.unsubscribed_at = None
                    subscriber.save()
                    message = 'Welcome back! You have been resubscribed to our newsletter.'
                else:
                    message = 'You are already subscribed to our newsletter.'
            else:
                message = 'Successfully subscribed to newsletter!'
                
                # Send notification email to admin
                try:
                    admin_email = getattr(settings, 'COMPANY_EMAIL', 'admin@amiragold.trade')
                    total_subscribers = NewsletterSubscriber.objects.filter(is_active=True).count()
                    
                    send_mail(
                        subject=f'🎉 New Newsletter Subscriber - {email}',
                        message=f'''New newsletter subscription!

Subscriber Email: {email}
Subscriber Name: {name or "Not provided"}
Subscribed At: {subscriber.subscribed_at.strftime("%Y-%m-%d %H:%M UTC")}

Total Active Subscribers: {total_subscribers}

View all subscribers: https://amiragold.trade/admin/store/newslettersubscriber/

--
Amira Gold Newsletter System
''',
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[admin_email],
                        fail_silently=True,
                    )
                except Exception:
                    pass  # Don't fail signup if email fails
            
            return JsonResponse({
                'status': 'success',
                'message': message
            })
        except Exception as e:
            return JsonResponse({
                'status': 'error',
                'message': str(e)
            }, status=400)
    
    return JsonResponse({'status': 'error', 'message': 'Invalid method'}, status=405)
