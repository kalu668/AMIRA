"""
Direct Crypto Wallet Checkout View
Customers send crypto directly to your wallets
"""
import uuid
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.conf import settings
from .models import Order, OrderItem
from .services import CartService
from .wallet_config import get_all_wallets, generate_qr_code_url, get_payment_instructions, get_wallet_info


@login_required
def checkout_direct(request):
    """Direct wallet checkout - customer sends crypto to your wallet"""
    cart = CartService.get_or_create_cart(request.user)
    
    if cart.total_items == 0:
        messages.warning(request, 'Your cart is empty.')
        return redirect('shop:cart')
    
    if request.method == 'POST':
        # Get form data
        shipping_name = request.POST.get('shipping_name', '').strip()
        shipping_phone = request.POST.get('shipping_phone', '').strip()
        shipping_email = request.POST.get('shipping_email', '').strip()
        shipping_address = request.POST.get('shipping_address', '').strip()
        shipping_city = request.POST.get('shipping_city', '').strip()
        shipping_state = request.POST.get('shipping_state', '').strip()
        shipping_zip = request.POST.get('shipping_zip', '').strip()
        shipping_country = request.POST.get('shipping_country', '').strip()
        notes = request.POST.get('notes', '').strip()
        pay_currency = request.POST.get('pay_currency', '').lower()
        transaction_hash = request.POST.get('transaction_hash', '').strip()
        
        # Validate required fields
        if not all([shipping_name, shipping_email, shipping_address, shipping_city, 
                    shipping_country, pay_currency]):
            messages.error(request, 'Please fill in all required fields.')
            return redirect('shop:checkout')
        
        if not transaction_hash:
            messages.error(request, 'Please provide your transaction hash/ID after sending payment.')
            return redirect('shop:checkout')
        
        # Create order
        order = Order.objects.create(
            user=request.user,
            order_number=f'AMR-{str(uuid.uuid4())[:8].upper()}',
            shipping_name=shipping_name,
            shipping_phone=shipping_phone,
            shipping_email=shipping_email,
            shipping_address=shipping_address,
            shipping_city=shipping_city,
            shipping_state=shipping_state,
            shipping_zip=shipping_zip,
            shipping_country=shipping_country,
            payment_method=f'crypto_{pay_currency}',
            notes=notes,
            subtotal=cart.total_price,
            shipping_cost=0,
            total=cart.total_price,
            payment_status='pending',
            payment_id=transaction_hash  # Store transaction hash
        )
        
        # Create order items
        for cart_item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                product_name=cart_item.product.name,
                product_karat=cart_item.product.karat,
                product_weight=cart_item.product.weight_grams,
                price=cart_item.product.current_price,
                quantity=cart_item.quantity
            )
        
        # Send confirmation emails
        try:
            wallet_info = get_wallet_info(pay_currency)
            
            # Customer email
            subject = f'Order Confirmation - #{order.order_number}'
            html = render_to_string('emails/order_confirmation_direct.html', {
                'order': order,
                'wallet_info': wallet_info,
                'transaction_hash': transaction_hash,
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
            
            # Admin email
            admin_subject = f'🔔 New Crypto Order #{order.order_number}'
            admin_html = render_to_string('emails/admin_new_order_crypto.html', {
                'order': order,
                'wallet_info': wallet_info,
                'transaction_hash': transaction_hash,
                'company_name': settings.COMPANY_NAME,
                'website': settings.COMPANY_WEBSITE
            })
            admin_email = EmailMultiAlternatives(
                admin_subject, 
                strip_tags(admin_html), 
                settings.DEFAULT_FROM_EMAIL, 
                [settings.COMPANY_EMAIL]
            )
            admin_email.attach_alternative(admin_html, "text/html")
            admin_email.send(fail_silently=True)
        except Exception as e:
            print(f"Email error: {e}")
        
        # Clear cart
        cart.items.all().delete()
        
        # Success message
        messages.success(request, 
            f'✅ Order placed! Order #{order.order_number}. '
            'We will verify your payment and update you via email within 24 hours.'
        )
        
        # Redirect to order detail
        return redirect('shop:order_detail', order_id=order.id)
    
    # GET request - show checkout form with wallets
    wallets = get_all_wallets()
    
    # Add QR codes and instructions to wallets
    for code, wallet in wallets.items():
        wallet['qr_code_url'] = generate_qr_code_url(wallet['address'])
        wallet['instructions'] = get_payment_instructions(code)
        wallet['code'] = code
    
    context = {
        'cart': cart,
        'user': request.user,
        'wallets': wallets,
        'cart_total': cart.total_price
    }
    return render(request, 'store/checkout_direct.html', context)
