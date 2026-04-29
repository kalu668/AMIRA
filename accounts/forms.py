from django import forms
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
import re
import time

User = get_user_model()


class HoneypotMixin:
    """Anti-spam honeypot mixin - bots fill hidden fields, humans don't"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Honeypot field - should remain empty
        self.fields['website_url'] = forms.CharField(
            required=False,
            widget=forms.TextInput(attrs={
                'class': 'hp-field',
                'tabindex': '-1',
                'autocomplete': 'off',
                'style': 'position: absolute; left: -9999px; opacity: 0; height: 0;'
            })
        )
        # Timestamp field to check submission time
        self.fields['form_time'] = forms.CharField(
            required=False,
            initial=str(int(time.time())),
            widget=forms.HiddenInput()
        )
    
    def clean(self):
        cleaned_data = super().clean()
        
        # Check honeypot - should be empty
        honeypot = cleaned_data.get('website_url', '')
        if honeypot:
            raise ValidationError('Spam detected. Please try again.')
        
        # Check submission time - must be > 3 seconds (bots submit instantly)
        form_time = cleaned_data.get('form_time', '0')
        try:
            submit_time = int(form_time)
            if time.time() - submit_time < 3:
                raise ValidationError('Please wait a moment before submitting.')
        except (ValueError, TypeError):
            pass
        
        return cleaned_data


class UserRegistrationForm(HoneypotMixin, forms.ModelForm):
    """User registration form with validation and anti-spam"""
    password1 = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Create a password'})
    )
    password2 = forms.CharField(
        label='Confirm Password',
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Confirm your password'})
    )
    
    class Meta:
        model = User
        fields = ['email', 'full_name', 'phone']
        widgets = {
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'your.email@example.com'}),
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Full Name'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+1 (555) 123-4567'}),
        }
    
    def clean_email(self):
        email = self.cleaned_data.get('email', '').lower().strip()
        if User.objects.filter(email=email).exists():
            raise ValidationError('This email address is already registered.')
        # Block disposable email domains
        disposable_domains = ['tempmail.com', 'guerrillamail.com', '10minutemail.com', 'throwaway.email']
        domain = email.split('@')[-1] if '@' in email else ''
        if domain in disposable_domains:
            raise ValidationError('Please use a valid email address.')
        return email
    
    def clean_password1(self):
        password = self.cleaned_data.get('password1')
        if len(password) < 8:
            raise ValidationError('Password must be at least 8 characters long.')
        if not re.search(r'[A-Za-z]', password):
            raise ValidationError('Password must contain at least one letter.')
        if not re.search(r'[0-9]', password):
            raise ValidationError('Password must contain at least one number.')
        return password
    
    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')
        
        if password1 and password2 and password1 != password2:
            raise ValidationError('Passwords do not match.')
        
        return cleaned_data
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user


class ProfileUpdateForm(forms.ModelForm):
    """Update user profile information"""
    
    class Meta:
        model = User
        fields = ['full_name', 'phone', 'address', 'city', 'country']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'country': forms.TextInput(attrs={'class': 'form-control'}),
        }


class UserProfileForm(forms.ModelForm):
    """User profile editing form"""
    
    class Meta:
        model = User
        fields = ['full_name', 'phone', 'address', 'city', 'country']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Full Name'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+1 (555) 123-4567'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Your Address'}),
            'city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'City'}),
            'country': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Country'}),
        }
