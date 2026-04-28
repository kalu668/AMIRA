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


def tawkto_settings(request):
    """Add Tawk.to chat settings from environment variables to all templates"""
    tawkto_property_id = getattr(settings, 'TAWKTO_PROPERTY_ID', None)
    tawkto_widget_id = getattr(settings, 'TAWKTO_WIDGET_ID', None)
    return {
        'tawkto_property_id': tawkto_property_id,
        'tawkto_widget_id': tawkto_widget_id,
        'tawkto_enabled': bool(tawkto_property_id and tawkto_widget_id and 
                               tawkto_property_id != 'your_property_id_here' and 
                               tawkto_widget_id != 'your_widget_id_here')
    }
