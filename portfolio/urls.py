from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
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

handler404 = 'main.views.custom_404'
handler500 = 'main.views.custom_500'
