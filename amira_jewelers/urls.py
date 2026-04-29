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


def sitemap_xml(request):
    """Serve sitemap.xml for search engines"""
    content = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://amiragold.trade/</loc>
    <changefreq>daily</changefreq>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>https://amiragold.trade/shop/</loc>
    <changefreq>daily</changefreq>
    <priority>0.9</priority>
  </url>
  <url>
    <loc>https://amiragold.trade/shop/category/rings/</loc>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>https://amiragold.trade/shop/category/necklaces/</loc>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>https://amiragold.trade/shop/category/bracelets/</loc>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>https://amiragold.trade/shop/category/earrings/</loc>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>https://amiragold.trade/about/</loc>
    <changefreq>monthly</changefreq>
    <priority>0.6</priority>
  </url>
  <url>
    <loc>https://amiragold.trade/contact/</loc>
    <changefreq>monthly</changefreq>
    <priority>0.6</priority>
  </url>
  <url>
    <loc>https://amiragold.trade/faq/</loc>
    <changefreq>monthly</changefreq>
    <priority>0.5</priority>
  </url>
  <url>
    <loc>https://amiragold.trade/reviews/</loc>
    <changefreq>weekly</changefreq>
    <priority>0.7</priority>
  </url>
</urlset>"""
    return HttpResponse(content, content_type='application/xml')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('robots.txt', robots_txt, name='robots_txt'),
    path('sitemap.xml', sitemap_xml, name='sitemap_xml'),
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

