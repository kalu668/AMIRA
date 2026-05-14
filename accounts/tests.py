from django.test import TestCase, Client
from django.urls import reverse
from .models import CustomUser


class CustomUserModelTests(TestCase):
    """Tests for CustomUser model"""
    
    def test_create_user(self):
        """Test creating a regular user"""
        user = CustomUser.objects.create_user(
            email='test@example.com',
            password='testpass123',
            full_name='Test User'
        )
        self.assertEqual(user.email, 'test@example.com')
        self.assertEqual(user.full_name, 'Test User')
        self.assertTrue(user.is_active)
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
    
    def test_create_superuser(self):
        """Test creating a superuser"""
        admin = CustomUser.objects.create_superuser(
            email='admin@example.com',
            password='adminpass123',
            full_name='Admin User'
        )
        self.assertTrue(admin.is_staff)
        self.assertTrue(admin.is_superuser)
    
    def test_email_required(self):
        """Test that email is required"""
        with self.assertRaises(ValueError):
            CustomUser.objects.create_user(email='', password='test123', full_name='Test')
    
    def test_first_name_property(self):
        """Test first_name property extracts first word"""
        user = CustomUser.objects.create_user(
            email='test@example.com',
            password='test123',
            full_name='John Doe Smith'
        )
        self.assertEqual(user.first_name, 'John')


class AuthenticationTests(TestCase):
    """Tests for authentication views"""
    
    def setUp(self):
        self.client = Client()
        self.user = CustomUser.objects.create_user(
            email='testuser@example.com',
            password='securepass123',
            full_name='Test User'
        )
    
    def test_login_page_loads(self):
        """Test login page is accessible"""
        response = self.client.get(reverse('accounts:login'))
        self.assertEqual(response.status_code, 200)
    
    def test_signup_page_loads(self):
        """Test signup page is accessible"""
        response = self.client.get(reverse('accounts:signup'))
        self.assertEqual(response.status_code, 200)
    
    def test_login_success(self):
        """Test successful login redirects to dashboard"""
        response = self.client.post(reverse('accounts:login'), {
            'email': 'testuser@example.com',
            'password': 'securepass123'
        })
        self.assertRedirects(response, reverse('dashboard:dashboard'))
    
    def test_login_invalid_credentials(self):
        """Test login with wrong password shows error"""
        response = self.client.post(reverse('accounts:login'), {
            'email': 'testuser@example.com',
            'password': 'wrongpassword'
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Invalid email or password')
    
    def test_logout(self):
        """Test logout works correctly"""
        self.client.login(username='testuser@example.com', password='securepass123')
        response = self.client.get(reverse('accounts:logout'))
        self.assertRedirects(response, '/')
    
    def test_authenticated_user_redirected_from_login(self):
        """Test logged-in user is redirected from login page"""
        self.client.login(username='testuser@example.com', password='securepass123')
        response = self.client.get(reverse('accounts:login'))
        self.assertRedirects(response, reverse('dashboard:dashboard'))

