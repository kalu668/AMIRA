from django import forms
from django.core.exceptions import ValidationError
from .models import Review


class ReviewSubmitForm(forms.ModelForm):
    """Form for submitting product reviews"""
    
    class Meta:
        model = Review
        fields = ['rating', 'title', 'content', 'image']
        widgets = {
            'rating': forms.Select(attrs={'class': 'form-select'}),
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Brief summary of your review (optional)'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Share your experience with our jewelry...',
                'rows': 5
            }),
            'image': forms.FileInput(attrs={'class': 'form-control'})
        }
        labels = {
            'rating': 'Your Rating',
            'title': 'Review Title (Optional)',
            'content': 'Your Review',
            'image': 'Add a Photo (Optional)'
        }
    
    def clean_content(self):
        content = self.cleaned_data.get('content', '').strip()
        if len(content) < 10:
            raise ValidationError('Review must be at least 10 characters long.')
        return content
