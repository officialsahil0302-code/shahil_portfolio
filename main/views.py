import os
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import FileResponse, Http404, HttpResponse
from django.conf import settings
from django.db.models import Q
from django.core.mail import send_mail
from .models import (
    Profile, Education, Experience, SkillCategory, Skill, Project,
    Certificate, Achievement, Language, SecurityTopic,
    SecurityProject, LabExperience, BlogCategory, BlogPost, Resume
)
from .forms import ContactForm


def home(request):
    profile = Profile.objects.first()
    projects = Project.objects.filter(featured=True)[:3]
    skills = SkillCategory.objects.prefetch_related('skills').all()
    experiences = Experience.objects.all()
    educations = Education.objects.all()
    context = {
        'profile': profile,
        'projects': projects,
        'skills': skills,
        'experiences': experiences,
        'educations': educations,
        'active': 'home',
    }
    return render(request, 'main/home.html', context)


def about(request):
    profile = Profile.objects.first()
    educations = Education.objects.all()
    experiences = Experience.objects.all()
    languages = Language.objects.all()
    skill_categories = SkillCategory.objects.prefetch_related('skills').all()
    context = {
        'profile': profile,
        'educations': educations,
        'experiences': experiences,
        'languages': languages,
        'skill_categories': skill_categories,
        'active': 'about',
    }
    return render(request, 'main/about.html', context)


def skills(request):
    skill_categories = SkillCategory.objects.prefetch_related('skills').all()
    total_skills = sum(cat.skills.count() for cat in skill_categories)
    context = {
        'skill_categories': skill_categories,
        'total_skills': total_skills,
        'active': 'skills',
    }
    return render(request, 'main/skills.html', context)


def projects(request):
    query = request.GET.get('q', '').strip()
    selected_category = request.GET.get('category', '').strip()
    selected_tech = request.GET.get('tech', '').strip()

    projects_qs = Project.objects.all()

    if query:
        projects_qs = projects_qs.filter(
            Q(title__icontains=query) |
            Q(subtitle__icontains=query) |
            Q(description__icontains=query) |
            Q(tech_stack__icontains=query) |
            Q(category__icontains=query)
        )

    if selected_category and selected_category.lower() != 'all':
        projects_qs = projects_qs.filter(category__iexact=selected_category)

    if selected_tech and selected_tech.lower() != 'all':
        projects_qs = projects_qs.filter(tech_stack__icontains=selected_tech)

    # Categories list
    all_categories = list(
        Project.objects.exclude(category='')
        .values_list('category', flat=True)
        .distinct()
    )

    # Popular technologies filter list
    popular_techs = ['Python', 'Django', 'PHP', 'Arduino', 'Java', 'C++', 'MySQL', 'AJAX']

    # Featured projects
    featured_projects = Project.objects.filter(featured=True)

    context = {
        'projects': projects_qs,
        'featured_projects': featured_projects,
        'categories': all_categories,
        'popular_techs': popular_techs,
        'query': query,
        'selected_category': selected_category,
        'selected_tech': selected_tech,
        'active': 'projects',
    }
    return render(request, 'main/projects.html', context)


def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    related_projects = Project.objects.exclude(pk=pk).filter(
        Q(category=project.category) | Q(featured=True)
    )[:3]
    if not related_projects.exists():
        related_projects = Project.objects.exclude(pk=pk)[:3]

    prev_project = Project.objects.filter(order__lt=project.order).order_by('-order').first()
    next_project = Project.objects.filter(order__gt=project.order).order_by('order').first()

    context = {
        'project': project,
        'related_projects': related_projects,
        'prev_project': prev_project,
        'next_project': next_project,
        'active': 'projects',
    }
    return render(request, 'main/project_detail.html', context)


def certifications(request):
    certs = Certificate.objects.all()
    achievements = Achievement.objects.all()
    context = {
        'certs': certs,
        'achievements': achievements,
        'active': 'certifications',
    }
    return render(request, 'main/certifications.html', context)


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_obj = form.save(commit=False)
            # Record client IP and user agent safely
            x_forwarded = request.META.get('HTTP_X_FORWARDED_FOR')
            if x_forwarded:
                contact_obj.ip_address = x_forwarded.split(',')[0].strip()
            else:
                contact_obj.ip_address = request.META.get('REMOTE_ADDR')
            contact_obj.user_agent = request.META.get('HTTP_USER_AGENT', '')[:300]
            contact_obj.save()

            # Email notification dispatch
            recipient = getattr(settings, 'NOTIFICATION_EMAIL', 'officialsahil0302@gmail.com')
            sender = getattr(settings, 'DEFAULT_FROM_EMAIL', 'Shahil B.K. <officialsahil0302@gmail.com>')
            subject = f"[Portfolio Contact] {contact_obj.name}: {contact_obj.subject}"
            body = (
                f"You have received a new message through your portfolio contact form:\n\n"
                f"From: {contact_obj.name} <{contact_obj.email}>\n"
                f"Subject: {contact_obj.subject}\n"
                f"Date: {contact_obj.created_at.strftime('%Y-%m-%d %H:%M:%S')}\n"
                f"IP Address: {contact_obj.ip_address}\n\n"
                f"Message Content:\n"
                f"--------------------------------------------------\n"
                f"{contact_obj.message}\n"
                f"--------------------------------------------------\n\n"
                f"Manage messages in Django Admin: {request.build_absolute_uri('/admin/main/contact/')}\n"
            )
            try:
                send_mail(subject, body, sender, [recipient], fail_silently=True)
            except Exception:
                pass

            messages.success(
                request,
                f"Thank you, {contact_obj.name}! Your message has been sent successfully. I'll get back to you soon."
            )
            return redirect('contact')
        else:
            messages.error(
                request,
                "Could not send your message. Please correct the highlighted errors below."
            )
    else:
        form = ContactForm()

    profile = Profile.objects.first()
    context = {
        'form': form,
        'profile': profile,
        'active': 'contact',
    }
    return render(request, 'main/contact.html', context)


def download_cv(request):
    """
    Serve active CV/Resume PDF.
    Priority 1: Active Resume model instance uploaded through Django Admin.
    Priority 2: Profile.resume_file if uploaded.
    Priority 3: Static file in media/cv/shahil_cv.pdf.
    """
    # 1. Check active Resume model
    active_resume = Resume.objects.filter(is_active=True).first()
    if active_resume and active_resume.file and os.path.exists(active_resume.file.path):
        return FileResponse(
            active_resume.file.open('rb'),
            content_type='application/pdf',
            as_attachment=True,
            filename='Shahil_BK_Resume.pdf'
        )

    # 2. Check Profile model resume_file
    profile = Profile.objects.first()
    if profile and profile.resume_file and os.path.exists(profile.resume_file.path):
        return FileResponse(
            profile.resume_file.open('rb'),
            content_type='application/pdf',
            as_attachment=True,
            filename='Shahil_BK_Resume.pdf'
        )

    # 3. Fallback to media/cv/shahil_cv.pdf
    cv_path = os.path.join(settings.MEDIA_ROOT, 'cv', 'shahil_cv.pdf')
    if os.path.exists(cv_path):
        response = FileResponse(
            open(cv_path, 'rb'),
            content_type='application/pdf'
        )
        response['Content-Disposition'] = 'attachment; filename="Shahil_BK_Resume.pdf"'
        return response

    return render(request, 'main/cv_unavailable.html', {'active': ''})


def global_search(request):
    """
    Unified global search querying projects, blog articles, skills,
    security roadmap items, certifications, and experience records.
    """
    query = request.GET.get('q', '').strip()
    results = {
        'projects': [],
        'blog_posts': [],
        'skills': [],
        'security_topics': [],
        'certificates': [],
        'experiences': [],
    }
    total_matches = 0

    if query:
        # 1. Projects
        results['projects'] = list(Project.objects.filter(
            Q(title__icontains=query) |
            Q(subtitle__icontains=query) |
            Q(description__icontains=query) |
            Q(tech_stack__icontains=query) |
            Q(category__icontains=query)
        ))

        # 2. Blog Posts
        results['blog_posts'] = list(BlogPost.objects.filter(is_published=True).filter(
            Q(title__icontains=query) |
            Q(summary__icontains=query) |
            Q(content__icontains=query) |
            Q(tags__icontains=query) |
            Q(category__name__icontains=query)
        ).select_related('category'))

        # 3. Skills
        results['skills'] = list(Skill.objects.filter(
            Q(name__icontains=query) |
            Q(category__name__icontains=query)
        ).select_related('category'))

        # 4. Security Topics
        results['security_topics'] = list(SecurityTopic.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(tools_techniques__icontains=query)
        ))

        # 5. Certificates
        results['certificates'] = list(Certificate.objects.filter(
            Q(name__icontains=query) |
            Q(issuer__icontains=query) |
            Q(mode__icontains=query)
        ))

        # 6. Experiences
        results['experiences'] = list(Experience.objects.filter(
            Q(title__icontains=query) |
            Q(organization__icontains=query) |
            Q(technologies__icontains=query) |
            Q(responsibilities__icontains=query)
        ))

        total_matches = sum(len(items) for items in results.values())

    context = {
        'query': query,
        'results': results,
        'total_matches': total_matches,
        'active': 'search',
    }
    return render(request, 'main/search_results.html', context)


def robots_txt(request):
    """Serve dynamic robots.txt pointing to the XML sitemap."""
    site_url = getattr(settings, 'SITE_URL', 'http://127.0.0.1:8000').rstrip('/')
    lines = [
        "User-agent: *",
        "Disallow: /admin/",
        "Allow: /",
        "",
        f"Sitemap: {site_url}/sitemap.xml",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain; charset=utf-8")


def custom_404(request, exception=None):
    """Custom 404 handler with black & purple cyberpunk design."""
    return render(request, '404.html', {'active': ''}, status=404)


def custom_500(request):
    """Custom 500 handler with defensive error reporting."""
    return render(request, '500.html', {'active': ''}, status=500)


def cybersecurity(request):
    topics = SecurityTopic.objects.all()
    projects = SecurityProject.objects.all()
    labs = LabExperience.objects.all()
    certs = Certificate.objects.all()
    achievements = Achievement.objects.all()

    total_topics = topics.count()
    practiced_count = topics.filter(status__in=['PRACTICED', 'COMPLETED']).count()
    learning_count = topics.filter(status='LEARNING').count()
    planned_count = topics.filter(status='PLANNED').count()

    context = {
        'topics': topics,
        'projects': projects,
        'labs': labs,
        'certs': certs,
        'achievements': achievements,
        'total_topics': total_topics,
        'practiced_count': practiced_count,
        'learning_count': learning_count,
        'planned_count': planned_count,
        'active': 'cybersecurity',
    }
    return render(request, 'main/cybersecurity.html', context)


def blog_list(request):
    query = request.GET.get('q', '').strip()
    category_slug = request.GET.get('category', '').strip()

    posts_qs = BlogPost.objects.filter(is_published=True).select_related('category', 'author')

    if query:
        posts_qs = posts_qs.filter(
            Q(title__icontains=query) |
            Q(summary__icontains=query) |
            Q(content__icontains=query) |
            Q(tags__icontains=query) |
            Q(category__name__icontains=query)
        )

    selected_category = None
    if category_slug:
        selected_category = get_object_or_404(BlogCategory, slug=category_slug)
        posts_qs = posts_qs.filter(category=selected_category)

    # Featured posts (only on default view without query or category filter)
    featured_posts = []
    if not query and not category_slug:
        featured_posts = BlogPost.objects.filter(is_published=True, is_featured=True).select_related('category')[:2]

    categories = BlogCategory.objects.all()

    context = {
        'posts': posts_qs,
        'featured_posts': featured_posts,
        'categories': categories,
        'selected_category': selected_category,
        'query': query,
        'total_posts': BlogPost.objects.filter(is_published=True).count(),
        'active': 'blog',
    }
    return render(request, 'main/blog_list.html', context)


def blog_detail(request, slug):
    if request.user.is_staff:
        post = get_object_or_404(BlogPost.objects.select_related('category', 'author'), slug=slug)
    else:
        post = get_object_or_404(BlogPost.objects.select_related('category', 'author'), slug=slug, is_published=True)

    # Related articles (same category, excluding this post)
    related_posts = BlogPost.objects.filter(
        is_published=True,
        category=post.category
    ).exclude(pk=post.pk)[:3]

    if related_posts.count() < 3:
        # Backfill with other featured or recent posts
        additional_posts = BlogPost.objects.filter(
            is_published=True
        ).exclude(pk=post.pk).exclude(pk__in=related_posts.values_list('pk', flat=True))[:(3 - related_posts.count())]
        related_posts = list(related_posts) + list(additional_posts)

    prev_post = BlogPost.objects.filter(
        is_published=True,
        created_date__lt=post.created_date
    ).order_by('-created_date').first()

    next_post = BlogPost.objects.filter(
        is_published=True,
        created_date__gt=post.created_date
    ).order_by('created_date').first()

    categories = BlogCategory.objects.all()

    context = {
        'post': post,
        'related_posts': related_posts,
        'prev_post': prev_post,
        'next_post': next_post,
        'categories': categories,
        'active': 'blog',
    }
    return render(request, 'main/blog_detail.html', context)
