from django.http import JsonResponse
from django.views.decorators.cache import cache_page
from .live_activity import LiveActivity, StockAlert
from .gold_price_api import get_current_gold_price, get_gold_price_trend
import random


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


def newsletter_signup(request):
    """API endpoint for newsletter signup"""
    if request.method == 'POST':
        import json
        try:
            data = json.loads(request.body)
            email = data.get('email')
            name = data.get('name', '')
            
            # TODO: Save to database or email service
            # For now, just return success
            
            return JsonResponse({
                'status': 'success',
                'message': 'Successfully subscribed to newsletter'
            })
        except Exception as e:
            return JsonResponse({
                'status': 'error',
                'message': str(e)
            }, status=400)
    
    return JsonResponse({'status': 'error', 'message': 'Invalid method'}, status=405)
