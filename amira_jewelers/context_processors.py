"""
Context processors for Amira Jewelers
"""
from django.conf import settings


def site_settings(request):
    """Add company settings to all templates"""
    return {
        'COMPANY_NAME': settings.COMPANY_NAME,
        'COMPANY_EMAIL': settings.COMPANY_EMAIL,
        'COMPANY_PHONE': settings.COMPANY_PHONE,
        'COMPANY_ADDRESS': settings.COMPANY_ADDRESS,
        'COMPANY_WEBSITE': settings.COMPANY_WEBSITE,
        'DEBUG': settings.DEBUG,
    }


def smartsupp_settings(request):
    """Add Smartsupp chat settings from environment variables to all templates"""
    smartsupp_key = getattr(settings, 'SMARTSUPP_API_KEY', None)
    return {
        'smartsupp_api_key': smartsupp_key,
        'smartsupp_enabled': bool(smartsupp_key and smartsupp_key != 'your_smartsupp_api_key_here')
    }
