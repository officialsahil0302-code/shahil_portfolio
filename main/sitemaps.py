from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import BlogPost, Project

class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = 'weekly'

    def items(self):
        return [
            'home',
            'about',
            'skills',
            'projects',
            'cybersecurity',
            'blog_list',
            'certifications',
            'contact',
        ]

    def location(self, item):
        return reverse(item)


class BlogPostSitemap(Sitemap):
    priority = 0.9
    changefreq = 'weekly'

    def items(self):
        return BlogPost.objects.filter(is_published=True).order_by('-created_date')

    def lastmod(self, obj):
        return obj.updated_date

    def location(self, obj):
        return reverse('blog_detail', kwargs={'slug': obj.slug})


class ProjectSitemap(Sitemap):
    priority = 0.85
    changefreq = 'monthly'

    def items(self):
        return Project.objects.all().order_by('order')

    def location(self, obj):
        return reverse('project_detail', kwargs={'pk': obj.pk})
