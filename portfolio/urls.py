from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.views.static import serve
from django.contrib.sitemaps.views import sitemap
from main.sitemaps import StaticViewSitemap, BlogPostSitemap, ProjectSitemap
from main import views as main_views

sitemaps = {
    'static': StaticViewSitemap,
    'blog': BlogPostSitemap,
    'projects': ProjectSitemap,
}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('robots.txt', main_views.robots_txt, name='robots_txt'),
    path('', include('main.urls')),
    # Media file serving (works in both development and production reverse proxies)
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]

# Static file serving (development & fallback when WhiteNoise is not active)
if settings.DEBUG:
    urlpatterns += staticfiles_urlpatterns()
else:
    _static_root = settings.STATIC_ROOT if settings.STATIC_ROOT.exists() else settings.STATICFILES_DIRS[0]
    urlpatterns += [
        re_path(r'^static/(?P<path>.*)$', serve, {'document_root': _static_root}),
    ]

handler404 = 'main.views.custom_404'
handler500 = 'main.views.custom_500'
