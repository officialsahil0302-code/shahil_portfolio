from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('skills/', views.skills, name='skills'),
    path('projects/', views.projects, name='projects'),
    path('projects/<int:pk>/', views.project_detail, name='project_detail'),
    path('certifications/', views.certifications, name='certifications'),
    path('cybersecurity/', views.cybersecurity, name='cybersecurity'),
    path('blog/', views.blog_list, name='blog_list'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),
    path('search/', views.global_search, name='global_search'),
    path('contact/', views.contact, name='contact'),
    path('cv/download/', views.download_cv, name='download_cv'),
]
