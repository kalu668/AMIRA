from django.http import JsonResponse
from django.views.decorators.cache import cache_page
from .live_activity import LiveActivity, StockAlert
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
