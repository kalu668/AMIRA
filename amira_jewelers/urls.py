"""
URL configuration for Amira Jewelers
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView
from django.http import HttpResponse
from dashboard.views import home


def robots_txt(request):
    """Serve robots.txt"""
    content = """User-agent: *
Allow: /
Disallow: /admin/
Disallow: /dashboard/
Disallow: /accounts/
Disallow: /api/
Disallow: /cart/
Disallow: /checkout/

Sitemap: https://amiragold.trade/sitemap.xml
Crawl-delay: 1
"""
    return HttpResponse(content, content_type='text/plain')


def security_txt(request):
    """Serve security.txt"""
    content = """Contact: mailto:security@amiragold.trade
Expires: 2027-12-31T23:59:59.000Z
Preferred-Languages: en
Canonical: https://amiragold.trade/.well-known/security.txt
"""
    return HttpResponse(content, content_type='text/plain')


def bing_site_auth(request):
    """Serve Bing Webmaster verification file"""
    content = """<?xml version="1.0"?>
<users>
	<user>D3CE117D7540420D47BD3FBF81664261</user>
</users>"""
    return HttpResponse(content, content_type='text/xml')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('robots.txt', robots_txt, name='robots_txt'),
    path('.well-known/security.txt', security_txt, name='security_txt'),
    path('BingSiteAuth.xml', bing_site_auth, name='bing_site_auth'),
    path('', home, name='home'),
    path('', include('dashboard.urls')),
    path('', include('accounts.urls')),
    path('shop/', include('store.urls')),
    path('reviews/', include('reviews.urls')),
    path('support/', include('support.urls')),
    path('notifications/', include('notifications.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])

