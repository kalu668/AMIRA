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
    """Add Smartsupp chat settings to all templates"""
    try:
        from dashboard.models import SmartsuppSettings
        smartsupp = SmartsuppSettings.get_settings()
        return {'smartsupp_settings': smartsupp}
    except Exception:
        # Return defaults if model not available (e.g., during migrations)
        return {'smartsupp_settings': None}
