"""
Store Views Module
Refactored with class-based views and service layer for better organization.
"""
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.http import JsonResponse
from django.views import View
from django.views.generic import ListView, DetailView, TemplateView
from django.core.paginator import Paginator

from .models import Category, Product, Cart
from .services import (
    ProductService, CartService, OrderService, 
    WishlistService, InquiryService
)
from .mixins import ShopLoginRequiredMixin, AjaxResponseMixin
from .forms import ProductInquiryForm, CheckoutForm


# =============================================================================
# PRODUCT VIEWS
# =============================================================================

class ProductListView(ShopLoginRequiredMixin, AjaxResponseMixin, ListView):
    """List all products with filtering and pagination"""
    model = Product
    template_name = 'store/product_list.html'
    context_object_name = 'products'
    paginate_by = 12
    
    def get_queryset(self):
        queryset = ProductService.get_active_products()
        
        # Build filters from request
        filters = {
            'category_slug': self.request.GET.get('category'),
            'collection': self.request.GET.get('collection'),
            'sale': self.request.GET.get('sale'),
            'karat': self.request.GET.get('karat'),
            'search': self.request.GET.get('search', ''),
        }
        
        # Apply filters
        queryset = ProductService.filter_products(queryset, filters)
        
        # Apply sorting
        sort = self.request.GET.get('sort', '-created_at')
        queryset = ProductService.sort_products(queryset, sort)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            'categories': Category.objects.filter(is_active=True),
            'current_category': self.request.GET.get('category'),
            'current_collection': self.request.GET.get('collection'),
            'current_karat': self.request.GET.get('karat'),
            'current_sort': self.request.GET.get('sort', '-created_at'),
            'search_query': self.request.GET.get('search', ''),
            'is_sale': self.request.GET.get('sale'),
            'total_products': self.get_queryset().count(),
        })
        return context
    
    def render_to_response(self, context, **kwargs):
        # Handle AJAX requests for infinite scroll
        if self.is_ajax():
            products = context['products']
            return JsonResponse({
                'products': [
                    ProductService.serialize_product(p) for p in products
                ],
                'has_next': context['page_obj'].has_next() if context.get('page_obj') else False,
                'next_page': context['page_obj'].next_page_number() if context.get('page_obj') and context['page_obj'].has_next() else None,
                'total_count': context['total_products'],
            })
        return super().render_to_response(context, **kwargs)


class CategoryDetailView(ShopLoginRequiredMixin, ListView):
    """Products in a specific category"""
    model = Product
    template_name = 'store/category_detail.html'
    context_object_name = 'products'
    paginate_by = 12
    
    def get_queryset(self):
        self.category = get_object_or_404(
            Category, 
            slug=self.kwargs['slug'], 
            is_active=True
        )
        return Product.objects.filter(
            category=self.category, 
            is_active=True
        ).select_related('category')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = self.category
        return context


class ProductDetailView(ShopLoginRequiredMixin, DetailView):
    """Single product detail page"""
    model = Product
    template_name = 'store/product_detail.html'
    context_object_name = 'product'
    
    def get_queryset(self):
        return Product.objects.filter(is_active=True).select_related('category')
    
    def get_object(self):
        obj = super().get_object()
        obj.increment_view()
        return obj
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        product = self.object
        
        context.update({
            'related_products': ProductService.get_related_products(product),
            'in_wishlist': WishlistService.is_in_wishlist(
                self.request.user, 
                product
            ),
        })
        return context


# =============================================================================
# WISHLIST VIEWS
# =============================================================================

class WishlistView(LoginRequiredMixin, ListView):
    """View user's wishlist"""
    template_name = 'store/wishlist.html'
    context_object_name = 'wishlist_items'
    
    def get_queryset(self):
        return WishlistService.get_user_wishlist(self.request.user)


class AddToWishlistView(LoginRequiredMixin, AjaxResponseMixin, View):
    """Add product to wishlist"""
    
    def get(self, request, product_id):
        product = get_object_or_404(Product, id=product_id, is_active=True)
        _, created = WishlistService.add_to_wishlist(request.user, product)
        
        if self.is_ajax():
            return JsonResponse({'success': True, 'created': created})
        
        if created:
            messages.success(request, f'{product.name} added to wishlist!')
        else:
            messages.info(request, f'{product.name} is already in your wishlist.')
        
        return redirect('shop:product_detail', slug=product.slug)
    
    def is_ajax(self):
        return self.request.headers.get('X-Requested-With') == 'XMLHttpRequest'


class RemoveFromWishlistView(LoginRequiredMixin, AjaxResponseMixin, View):
    """Remove product from wishlist"""
    
    def get(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)
        WishlistService.remove_from_wishlist(request.user, product_id)
        
        if self.is_ajax():
            return JsonResponse({'success': True})
        
        messages.success(request, f'{product.name} removed from wishlist.')
        return redirect('shop:wishlist')
    
    def is_ajax(self):
        return self.request.headers.get('X-Requested-With') == 'XMLHttpRequest'


# =============================================================================
# CART VIEWS
# =============================================================================

class CartView(LoginRequiredMixin, TemplateView):
    """View shopping cart"""
    template_name = 'store/cart.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cart'] = CartService.get_or_create_cart(self.request.user)
        return context


class AddToCartView(LoginRequiredMixin, AjaxResponseMixin, View):
    """Add product to cart"""
    
    def get(self, request, product_id):
        product = get_object_or_404(Product, id=product_id, is_active=True)
        CartService.add_item(request.user, product)
        cart = CartService.get_or_create_cart(request.user)
        
        if self.is_ajax():
            return JsonResponse({
                'success': True,
                'cart_count': cart.total_items,
                'message': f'{product.name} added to cart!'
            })
        
        messages.success(request, f'{product.name} added to cart!')
        return redirect('shop:product_detail', slug=product.slug)
    
    def is_ajax(self):
        return self.request.headers.get('X-Requested-With') == 'XMLHttpRequest'


class UpdateCartItemView(LoginRequiredMixin, View):
    """Update cart item quantity"""
    
    def post(self, request, item_id):
        action = request.POST.get('action')
        success, message = CartService.update_item_quantity(
            request.user, 
            item_id, 
            action
        )
        
        if not success:
            messages.error(request, message)
        elif action == 'remove' or (action == 'decrease' and message == "Item removed from cart"):
            messages.success(request, 'Item removed from cart.')
        
        return redirect('shop:cart')


class RemoveFromCartView(LoginRequiredMixin, AjaxResponseMixin, View):
    """Remove item from cart"""
    
    def get(self, request, item_id):
        from .models import CartItem
        
        try:
            cart_item = CartItem.objects.get(id=item_id, cart__user=request.user)
            product_name = cart_item.product.name
            cart_item.delete()
            
            if self.is_ajax():
                cart = CartService.get_or_create_cart(request.user)
                return JsonResponse({
                    'success': True,
                    'cart_count': cart.total_items,
                    'cart_total': float(cart.total_price)
                })
            
            messages.success(request, f'{product_name} removed from cart.')
        except CartItem.DoesNotExist:
            messages.error(request, 'Item not found.')
        
        return redirect('shop:cart')
    
    def is_ajax(self):
        return self.request.headers.get('X-Requested-With') == 'XMLHttpRequest'


class CartCountView(View):
    """API to get cart count (for navbar)"""
    
    def get(self, request):
        if request.user.is_authenticated:
            cart = CartService.get_or_create_cart(request.user)
            return JsonResponse({'count': cart.total_items})
        return JsonResponse({'count': 0})


# =============================================================================
# CHECKOUT & ORDER VIEWS
# =============================================================================

class CheckoutView(LoginRequiredMixin, View):
    """Checkout page"""
    template_name = 'store/checkout.html'
    
    def get(self, request):
        cart = CartService.get_or_create_cart(request.user)
        
        if cart.total_items == 0:
            messages.warning(request, 'Your cart is empty.')
            return redirect('shop:cart')
        
        form = CheckoutForm(initial={
            'shipping_name': request.user.full_name,
            'shipping_email': request.user.email,
            'shipping_phone': getattr(request.user, 'phone', ''),
        })
        
        return render(request, self.template_name, {
            'cart': cart,
            'form': form,
        })
    
    def post(self, request):
        cart = CartService.get_or_create_cart(request.user)
        
        if cart.total_items == 0:
            messages.warning(request, 'Your cart is empty.')
            return redirect('shop:cart')
        
        form = CheckoutForm(request.POST)
        
        if form.is_valid():
            shipping_data = {
                'name': form.cleaned_data['shipping_name'],
                'phone': form.cleaned_data['shipping_phone'],
                'email': form.cleaned_data['shipping_email'],
                'address': form.cleaned_data['shipping_address'],
                'city': form.cleaned_data['shipping_city'],
                'country': form.cleaned_data['shipping_country'],
            }
            
            payment_data = {
                'method': form.cleaned_data['payment_method'],
                'plan': form.cleaned_data['payment_plan'],
                'notes': form.cleaned_data.get('notes', ''),
            }
            
            try:
                order = OrderService.create_order(
                    request.user,
                    shipping_data,
                    payment_data
                )
                messages.success(request, f'Order {order.order_number} placed successfully!')
                return redirect('shop:order_detail', order_id=order.id)
            except ValueError as e:
                messages.error(request, str(e))
        else:
            messages.error(request, 'Please correct the errors below.')
        
        return render(request, self.template_name, {
            'cart': cart,
            'form': form,
        })


class OrderHistoryView(LoginRequiredMixin, ListView):
    """View order history"""
    template_name = 'store/order_history.html'
    context_object_name = 'orders'
    
    def get_queryset(self):
        return OrderService.get_user_orders(self.request.user)


class OrderDetailView(LoginRequiredMixin, DetailView):
    """View order details"""
    template_name = 'store/order_detail.html'
    context_object_name = 'order'
    pk_url_kwarg = 'order_id'
    
    def get_queryset(self):
        return OrderService.get_user_orders(self.request.user)


class PaymentDetailsView(LoginRequiredMixin, TemplateView):
    """Payment details page showing crypto payment instructions"""
    template_name = 'store/payment_details.html'
    
    def get(self, request):
        cart = CartService.get_or_create_cart(request.user)
        
        if cart.total_items == 0:
            messages.info(request, 'Your cart is empty. Add items before proceeding to payment.')
            return redirect('shop:product_list')
        
        return render(request, self.template_name, {'cart': cart})


# =============================================================================
# INQUIRY VIEWS
# =============================================================================

class ProductInquiryView(View):
    """Submit inquiry about a product"""
    
    def post(self, request, product_id):
        product = get_object_or_404(Product, id=product_id, is_active=True)
        
        form = ProductInquiryForm(request.POST)
        
        if form.is_valid():
            InquiryService.create_inquiry(
                product=product,
                user=request.user,
                data=form.cleaned_data
            )
            messages.success(request, 'Your inquiry has been submitted! We will contact you soon.')
        else:
            messages.error(request, 'Please fill in all required fields correctly.')
        
        return redirect('shop:product_detail', slug=product.slug)
    
    def get(self, request, product_id):
        product = get_object_or_404(Product, id=product_id, is_active=True)
        return redirect('shop:product_detail', slug=product.slug)


# =============================================================================
# LEGACY FUNCTION-BASED VIEWS (for backwards compatibility)
# =============================================================================

def product_list(request):
    """Legacy function view - redirects to class-based view"""
    return ProductListView.as_view()(request)


def cart_count(request):
    """API to get cart count (for navbar)"""
    return CartCountView.as_view()(request)
