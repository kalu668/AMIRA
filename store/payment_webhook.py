"""
NOWPayments Webhook Handler
Processes payment status updates
"""
import json
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.conf import settings
from .models import Order
from .crypto_payment import NOWPaymentsAPI


@csrf_exempt
@require_POST
def nowpayments_webhook(request):
    """
    Handle NOWPayments IPN (Instant Payment Notification)
    Called when payment status changes
    """
    try:
        # Parse webhook data
        data = json.loads(request.body)
        
        # Verify signature (optional but recommended)
        nowpayments = NOWPaymentsAPI()
        signature = request.headers.get('x-nowpayments-sig', '')
        
        if nowpayments.ipn_secret and not nowpayments.verify_ipn(data, signature):
            return HttpResponse('Invalid signature', status=403)
        
        # Extract payment info
        payment_id = data.get('payment_id')
        order_id = data.get('order_id')
        payment_status = data.get('payment_status')
        pay_amount = data.get('pay_amount')
        pay_currency = data.get('pay_currency')
        
        print(f"Webhook received: Order {order_id}, Status: {payment_status}")
        
        # Find order
        try:
            order = Order.objects.get(id=order_id)
        except Order.DoesNotExist:
            return HttpResponse('Order not found', status=404)
        
        # Update order based on payment status
        status_map = {
            'waiting': 'pending',
            'confirming': 'pending',
            'confirmed': 'paid',
            'sending': 'paid',
            'partially_paid': 'pending',
            'finished': 'paid',
            'failed': 'failed',
            'refunded': 'refunded',
            'expired': 'failed',
        }
        
        old_status = order.payment_status
        order.payment_status = status_map.get(payment_status, 'pending')
        order.payment_id = payment_id
        order.save()
        
        # Send email on successful payment
        if payment_status in ['finished', 'confirmed'] and old_status != 'paid':
            try:
                subject = f'Payment Confirmed - Order #{order.order_number}'
                html = render_to_string('emails/payment_confirmed.html', {
                    'order': order,
                    'pay_amount': pay_amount,
                    'pay_currency': pay_currency.upper(),
                    'company_name': settings.COMPANY_NAME,
                    'website': settings.COMPANY_WEBSITE
                })
                email = EmailMultiAlternatives(
                    subject, 
                    strip_tags(html), 
                    settings.DEFAULT_FROM_EMAIL, 
                    [order.shipping_email]
                )
                email.attach_alternative(html, "text/html")
                email.send(fail_silently=True)
            except Exception as e:
                print(f"Email error: {e}")
        
        return HttpResponse('OK', status=200)
        
    except Exception as e:
        print(f"Webhook error: {e}")
        return HttpResponse('Error processing webhook', status=500)


def check_payment_status(request, order_id):
    """
    Manual check of payment status (for order tracking page)
    """
    try:
        order = Order.objects.get(id=order_id, user=request.user)
        
        if order.payment_id:
            nowpayments = NOWPaymentsAPI()
            payment = nowpayments.get_payment_status(order.payment_id)
            
            if payment:
                payment_status = payment.get('payment_status')
                
                # Update order
                status_map = {
                    'finished': 'paid',
                    'confirmed': 'paid',
                    'failed': 'failed',
                    'expired': 'failed',
                }
                
                if payment_status in status_map:
                    order.payment_status = status_map[payment_status]
                    order.save()
                
                return JsonResponse({
                    'success': True,
                    'payment_status': payment_status,
                    'order_status': order.payment_status
                })
        
        return JsonResponse({'success': False, 'error': 'No payment found'})
        
    except Order.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'Order not found'}, status=404)
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)
