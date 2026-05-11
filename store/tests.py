from decimal import Decimal
from django.test import TestCase, Client
from django.urls import reverse
from accounts.models import CustomUser
from .models import Category, Product, Cart, CartItem, Order, Wishlist


class CategoryModelTests(TestCase):
    """Tests for Category model"""
    
    def test_category_creation(self):
        """Test category is created with auto-generated slug"""
        category = Category.objects.create(name='Gold Rings')
        self.assertEqual(category.slug, 'gold-rings')
        self.assertTrue(category.is_active)
    
    def test_category_string_representation(self):
        """Test category __str__ method"""
        category = Category.objects.create(name='Necklaces')
        self.assertEqual(str(category), 'Necklaces')


class ProductModelTests(TestCase):
    """Tests for Product model"""
    
    def setUp(self):
        self.category = Category.objects.create(name='Rings')
    
    def test_product_creation(self):
        """Test product is created correctly"""
        product = Product.objects.create(
            category=self.category,
            name='Gold Wedding Ring',
            description='Beautiful 22k gold ring',
            karat='22k',
            weight_grams=Decimal('5.50'),
            price=Decimal('1500.00')
        )
        self.assertEqual(product.name, 'Gold Wedding Ring')
        self.assertEqual(product.karat, '22k')
        self.assertTrue(product.slug.startswith('gold-wedding-ring'))
    
    def test_current_price_without_discount(self):
        """Test current_price returns regular price when no discount"""
        product = Product.objects.create(
            category=self.category,
            name='Test Ring',
            description='Test',
            weight_grams=Decimal('5.00'),
            price=Decimal('1000.00')
        )
        self.assertEqual(product.current_price, Decimal('1000.00'))
    
    def test_current_price_with_discount(self):
        """Test current_price returns discount price when set"""
        product = Product.objects.create(
            category=self.category,
            name='Sale Ring',
            description='On sale',
            weight_grams=Decimal('5.00'),
            price=Decimal('1000.00'),
            discount_price=Decimal('800.00')
        )
        self.assertEqual(product.current_price, Decimal('800.00'))
        self.assertTrue(product.has_discount)
        self.assertEqual(product.discount_percent, 20)
    
    def test_stock_status(self):
        """Test stock status display"""
        product = Product.objects.create(
            category=self.category,
            name='Stock Test',
            description='Test',
            weight_grams=Decimal('5.00'),
            price=Decimal('500.00'),
            stock_quantity=0
        )
        self.assertEqual(product.stock_status_display, 'Out of Stock')
        
        product.stock_quantity = 2
        self.assertEqual(product.stock_status_display, 'Only 2 left!')


class CartTests(TestCase):
    """Tests for Cart and CartItem models"""
    
    def setUp(self):
        self.user = CustomUser.objects.create_user(
            email='shopper@test.com',
            password='test123',
            full_name='Shopper'
        )
        self.category = Category.objects.create(name='Bracelets')
        self.product = Product.objects.create(
            category=self.category,
            name='Gold Bracelet',
            description='Lovely bracelet',
            weight_grams=Decimal('10.00'),
            price=Decimal('2000.00')
        )
    
    def test_cart_creation(self):
        """Test cart is created for user"""
        cart = Cart.objects.create(user=self.user)
        self.assertEqual(str(cart), f'Cart - {self.user.email}')
    
    def test_cart_item_subtotal(self):
        """Test cart item calculates subtotal correctly"""
        cart = Cart.objects.create(user=self.user)
        item = CartItem.objects.create(cart=cart, product=self.product, quantity=2)
        self.assertEqual(item.subtotal, Decimal('4000.00'))
    
    def test_cart_total(self):
        """Test cart total calculation"""
        cart = Cart.objects.create(user=self.user)
        CartItem.objects.create(cart=cart, product=self.product, quantity=3)
        self.assertEqual(cart.total_items, 3)
        self.assertEqual(cart.total_price, Decimal('6000.00'))


class WishlistTests(TestCase):
    """Tests for Wishlist model"""
    
    def setUp(self):
        self.user = CustomUser.objects.create_user(
            email='wisher@test.com',
            password='test123',
            full_name='Wisher'
        )
        self.category = Category.objects.create(name='Earrings')
        self.product = Product.objects.create(
            category=self.category,
            name='Gold Earrings',
            description='Pretty earrings',
            weight_grams=Decimal('3.00'),
            price=Decimal('800.00')
        )
    
    def test_add_to_wishlist(self):
        """Test adding product to wishlist"""
        wishlist = Wishlist.objects.create(user=self.user, product=self.product)
        self.assertEqual(self.user.wishlists.count(), 1)
        self.assertEqual(str(wishlist), f'{self.user.email} - {self.product.name}')


class OrderTests(TestCase):
    """Tests for Order model"""
    
    def setUp(self):
        self.user = CustomUser.objects.create_user(
            email='buyer@test.com',
            password='test123',
            full_name='Buyer Test'
        )
    
    def test_order_number_generated(self):
        """Test order number is auto-generated"""
        order = Order.objects.create(
            user=self.user,
            shipping_name='Buyer Test',
            shipping_phone='+1234567890',
            shipping_email='buyer@test.com',
            shipping_address='123 Gold St',
            shipping_city='Dubai',
            shipping_country='UAE',
            subtotal=Decimal('5000.00'),
            total=Decimal('5000.00')
        )
        self.assertTrue(order.order_number.startswith('AMN'))
        self.assertEqual(len(order.order_number), 11)
    
    def test_deposit_calculation(self):
        """Test 50% deposit calculation"""
        order = Order.objects.create(
            user=self.user,
            shipping_name='Test',
            shipping_phone='+1234567890',
            shipping_email='test@test.com',
            shipping_address='Address',
            shipping_city='City',
            shipping_country='Country',
            payment_plan='deposit',
            subtotal=Decimal('2000.00'),
            total=Decimal('2000.00')
        )
        self.assertEqual(order.deposit_amount, Decimal('1000.00'))
        self.assertEqual(order.remaining_amount, Decimal('1000.00'))


class StoreViewTests(TestCase):
    """Tests for store views"""
    
    def setUp(self):
        self.client = Client()
        self.user = CustomUser.objects.create_user(
            email='viewer@test.com',
            password='test123',
            full_name='Viewer'
        )
        self.category = Category.objects.create(name='Pendants')
        self.product = Product.objects.create(
            category=self.category,
            name='Gold Pendant',
            description='Beautiful pendant',
            weight_grams=Decimal('4.00'),
            price=Decimal('1200.00'),
            is_active=True
        )
    
    def test_product_list_requires_auth(self):
        """Test product list redirects unauthenticated users"""
        response = self.client.get(reverse('shop:product_list'))
        self.assertRedirects(response, reverse('accounts:signup'))
    
    def test_product_list_authenticated(self):
        """Test authenticated user can view products"""
        self.client.login(username='viewer@test.com', password='test123')
        response = self.client.get(reverse('shop:product_list'))
        self.assertEqual(response.status_code, 200)


class ServiceTests(TestCase):
    """Tests for service layer"""
    
    def setUp(self):
        self.user = CustomUser.objects.create_user(
            email='service@test.com',
            password='test123',
            full_name='Service Tester'
        )
        self.category = Category.objects.create(name='Chains')
        self.product = Product.objects.create(
            category=self.category,
            name='Gold Chain',
            description='Elegant chain',
            weight_grams=Decimal('8.00'),
            price=Decimal('1800.00'),
            is_active=True
        )
    
    def test_product_service_filter(self):
        """Test ProductService filtering"""
        from .services import ProductService
        
        queryset = ProductService.get_active_products()
        self.assertEqual(queryset.count(), 1)
        
        # Filter by category
        filtered = ProductService.filter_products(queryset, {'category_slug': 'chains'})
        self.assertEqual(filtered.count(), 1)
        
        # Filter by non-existent category
        filtered = ProductService.filter_products(queryset, {'category_slug': 'invalid'})
        self.assertEqual(filtered.count(), 0)
    
    def test_cart_service_add_item(self):
        """Test CartService add item"""
        from .services import CartService
        
        cart_item, created = CartService.add_item(self.user, self.product)
        self.assertTrue(created)
        self.assertEqual(cart_item.quantity, 1)
        
        # Add same item again
        cart_item, created = CartService.add_item(self.user, self.product)
        self.assertFalse(created)
        self.assertEqual(cart_item.quantity, 2)
    
    def test_cart_service_update_quantity(self):
        """Test CartService update quantity"""
        from .services import CartService
        
        cart_item, _ = CartService.add_item(self.user, self.product, quantity=3)
        
        success, _ = CartService.update_item_quantity(self.user, cart_item.id, 'decrease')
        self.assertTrue(success)
        cart_item.refresh_from_db()
        self.assertEqual(cart_item.quantity, 2)
    
    def test_wishlist_service(self):
        """Test WishlistService operations"""
        from .services import WishlistService
        
        # Add to wishlist
        _, created = WishlistService.add_to_wishlist(self.user, self.product)
        self.assertTrue(created)
        
        # Check if in wishlist
        self.assertTrue(WishlistService.is_in_wishlist(self.user, self.product))
        
        # Remove from wishlist
        removed = WishlistService.remove_from_wishlist(self.user, self.product.id)
        self.assertTrue(removed)
        self.assertFalse(WishlistService.is_in_wishlist(self.user, self.product))

