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


def tawk_settings(request):
    """Add Tawk.to chat settings to all templates"""
    try:
        from dashboard.models import TawkSettings
        tawk = TawkSettings.get_settings()
        return {'tawk_settings': tawk}
    except Exception:
        # Return defaults if model not available (e.g., during migrations)
        return {'tawk_settings': None}
