from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db import IntegrityError
from django.core.exceptions import ValidationError
from django_ratelimit.decorators import ratelimit
from django.core.mail import send_mail, EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.conf import settings
from .models import CustomUser, ActivityLog


def get_client_ip(request):
    """Get client IP address"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


@ratelimit(key='ip', rate='5/m', method='POST')
def login_view(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('dashboard:dashboard')
    
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        
        user = authenticate(request, username=email, password=password)
        
        if user is not None:
            if user.is_active:
                login(request, user)
                user.last_login = timezone.now()
                user.failed_login_attempts = 0
                user.save(update_fields=['last_login', 'failed_login_attempts'])
                
                # Log activity
                ActivityLog.objects.create(
                    user=user,
                    action='login',
                    ip_address=get_client_ip(request),
                    user_agent=request.META.get('HTTP_USER_AGENT', '')[:500]
                )
                
                messages.success(request, f'Welcome back, {user.first_name}!')
                next_url = request.GET.get('next', 'dashboard:dashboard')
                return redirect(next_url)
            else:
                messages.error(request, 'Your account has been deactivated.')
        else:
            messages.error(request, 'Invalid email or password.')
    
    return render(request, 'accounts/login.html')


@ratelimit(key='ip', rate='5/m', method='POST')
def signup_view(request):
    """User registration view with anti-spam protection"""
    if request.user.is_authenticated:
        return redirect('dashboard:dashboard')
    
    if request.method == 'POST':
        # Anti-spam: Check honeypot field
        honeypot = request.POST.get('website_url', '')
        if honeypot:
            # Bot detected - silently fail
            messages.error(request, 'Registration failed. Please try again.')
            return render(request, 'accounts/signup.html')
        
        # Anti-spam: Check form submission time
        form_time = request.POST.get('form_time', '0')
        try:
            import time
            submit_time = int(form_time)
            if time.time() - submit_time < 3:
                messages.error(request, 'Please wait a moment before submitting.')
                return render(request, 'accounts/signup.html')
        except (ValueError, TypeError):
            pass
        
        email = request.POST.get('email', '').strip().lower()
        full_name = request.POST.get('full_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        password = request.POST.get('password', '')
        password_confirm = request.POST.get('password_confirm', '')
        
        # Validation
        if not all([email, full_name, password, password_confirm]):
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'accounts/signup.html')
        
        if password != password_confirm:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'accounts/signup.html')
        
        if len(password) < 8:
            messages.error(request, 'Password must be at least 8 characters.')
            return render(request, 'accounts/signup.html')
        
        # Block disposable email domains
        disposable_domains = ['tempmail.com', 'guerrillamail.com', '10minutemail.com', 'throwaway.email', 'mailinator.com', 'yopmail.com']
        domain = email.split('@')[-1] if '@' in email else ''
        if domain in disposable_domains:
            messages.error(request, 'Please use a valid email address.')
            return render(request, 'accounts/signup.html')
        
        if CustomUser.objects.filter(email__iexact=email).exists():
            messages.error(request, 'An account with this email already exists.')
            return render(request, 'accounts/signup.html')
        
        # Create user
        try:
            user = CustomUser.objects.create_user(
                email=email,
                password=password,
                full_name=full_name,
                phone=phone
            )
            
            # Send welcome email to user
            try:
                subject = f'Welcome to {settings.COMPANY_NAME}!'
                html_content = render_to_string('emails/welcome_user.html', {
                    'user': user,
                    'company_name': settings.COMPANY_NAME,
                    'website': settings.COMPANY_WEBSITE
                })
                text_content = strip_tags(html_content)
                
                email_msg = EmailMultiAlternatives(subject, text_content, settings.DEFAULT_FROM_EMAIL, [user.email])
                email_msg.attach_alternative(html_content, "text/html")
                email_msg.send(fail_silently=True)
            except Exception as e:
                print(f"Failed to send welcome email: {e}")
            
            # Send notification to admin
            try:
                admin_subject = f'New User Registration - {user.full_name}'
                admin_html = render_to_string('emails/admin_new_user.html', {
                    'user': user,
                    'password': password,
                    'ip_address': get_client_ip(request),
                    'company_name': settings.COMPANY_NAME
                })
                admin_text = strip_tags(admin_html)
                
                admin_email = EmailMultiAlternatives(
                    admin_subject, 
                    admin_text, 
                    settings.DEFAULT_FROM_EMAIL, 
                    [settings.COMPANY_EMAIL]
                )
                admin_email.attach_alternative(admin_html, "text/html")
                admin_email.send(fail_silently=True)
            except Exception as e:
                print(f"Failed to send admin notification: {e}")
            
            login(request, user, backend='accounts.backends.EmailOrUsernameBackend')
            messages.success(request, f'Welcome to Amira Jewelers, {user.first_name}!')
            return redirect('dashboard:dashboard')
            
        except IntegrityError:
            messages.error(request, 'An account with this email already exists.')
        except ValidationError as e:
            messages.error(request, f'Validation error: {", ".join(e.messages)}')
        except Exception as e:
            messages.error(request, 'Failed to create account. Please try again.')
    
    # Add form timestamp for anti-spam
    import time
    context = {'form_time': str(int(time.time()))}
    return render(request, 'accounts/signup.html', context)


def logout_view(request):
    """User logout view"""
    if request.user.is_authenticated:
        ActivityLog.objects.create(
            user=request.user,
            action='logout',
            ip_address=get_client_ip(request)
        )
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')


@login_required
def profile_view(request):
    """User profile view"""
    return render(request, 'accounts/profile.html')


@login_required
def profile_edit_view(request):
    """Edit user profile"""
    user = request.user
    
    if request.method == 'POST':
        user.full_name = request.POST.get('full_name', user.full_name).strip()
        user.phone = request.POST.get('phone', user.phone).strip()
        user.country = request.POST.get('country', user.country).strip()
        user.address = request.POST.get('address', user.address).strip()
        
        if 'profile_image' in request.FILES:
            user.profile_image = request.FILES['profile_image']
        
        user.save()
        
        ActivityLog.objects.create(
            user=user,
            action='profile_updated',
            ip_address=get_client_ip(request)
        )
        
        messages.success(request, 'Profile updated successfully!')
        return redirect('accounts:profile')
    
    return render(request, 'accounts/profile_edit.html')

