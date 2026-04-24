from django import forms
from django.core.exceptions import ValidationError
from .models import ProductInquiry


class ProductInquiryForm(forms.ModelForm):
    """Form for product inquiries"""
    
    class Meta:
        model = ProductInquiry
        fields = ['name', 'email', 'phone', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Full Name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'your.email@example.com'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+1 (555) 123-4567'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Tell us about your inquiry...',
                'rows': 4
            })
        }
    
    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()
        # Remove common formatting characters
        cleaned = ''.join(c for c in phone if c.isdigit() or c == '+')
        if len(cleaned) < 10:
            raise ValidationError('Please enter a valid phone number.')
        return phone


class CheckoutForm(forms.Form):
    """Checkout form validation"""
    shipping_name = forms.CharField(
        max_length=255,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'})
    )
    shipping_phone = forms.CharField(
        max_length=20,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'})
    )
    shipping_email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email Address'})
    )
    shipping_address = forms.CharField(
        widget=forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Street Address', 'rows': 3})
    )
    shipping_city = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'City'})
    )
    shipping_country = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Country'})
    )
    payment_method = forms.ChoiceField(
        choices=[
            ('crypto', 'Cryptocurrency'),
            ('cod', 'Cash on Delivery'),
            ('bank_transfer', 'Bank Transfer'),
        ],
        widget=forms.RadioSelect()
    )
    payment_plan = forms.ChoiceField(
        choices=[
            ('full', 'Full Payment Now'),
            ('deposit', '50% Deposit - 50% After 1 Week'),
        ],
        widget=forms.RadioSelect()
    )
    notes = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Special instructions or notes (optional)',
            'rows': 3
        })
    )
