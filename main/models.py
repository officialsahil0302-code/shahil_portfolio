from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User
import math
from .validators import validate_pdf_file, validate_image_file


class Profile(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    location = models.CharField(max_length=200)
    linkedin = models.URLField(blank=True)
    github = models.URLField(blank=True)
    summary = models.TextField()
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True, validators=[validate_image_file])
    resume_file = models.FileField(upload_to='resumes/', blank=True, null=True, validators=[validate_pdf_file], help_text="Upload active PDF CV/Resume")

    def __str__(self):
        return self.name


class Education(models.Model):
    institution = models.CharField(max_length=200)
    degree = models.CharField(max_length=200)
    field = models.CharField(max_length=200, blank=True)
    location = models.CharField(max_length=200, blank=True)
    start_year = models.CharField(max_length=20, blank=True)
    end_year = models.CharField(max_length=50, blank=True)
    current_semester = models.CharField(max_length=50, blank=True, help_text="e.g. 7th Semester")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.degree} – {self.institution}"


class Experience(models.Model):
    title = models.CharField(max_length=200, help_text="Internship / Role title")
    organization = models.CharField(max_length=200, blank=True, help_text="Organization name if available")
    location = models.CharField(max_length=200, blank=True)
    duration = models.CharField(max_length=100, blank=True, help_text="Internship duration if available")
    start_date = models.CharField(max_length=50, blank=True)
    end_date = models.CharField(max_length=50, blank=True)
    technologies = models.CharField(max_length=300, blank=True, help_text="Comma-separated technologies used")
    responsibilities = models.TextField(blank=True, help_text="Responsibilities (one per line)")
    skills_developed = models.TextField(blank=True, help_text="Skills developed (one per line)")
    learning_outcomes = models.TextField(blank=True, help_text="Key learning outcomes (one per line)")
    order = models.PositiveIntegerField(default=0)
    is_current = models.BooleanField(default=False)

    class Meta:
        ordering = ['order']
        verbose_name_plural = 'Experience'

    def __str__(self):
        if self.organization:
            return f"{self.title} at {self.organization}"
        return self.title

    def tech_list(self):
        if self.technologies:
            return [t.strip() for t in self.technologies.split(',') if t.strip()]
        return []

    def responsibilities_list(self):
        if self.responsibilities:
            return [r.strip() for r in self.responsibilities.split('\n') if r.strip()]
        return []

    def skills_list(self):
        if self.skills_developed:
            return [s.strip() for s in self.skills_developed.split('\n') if s.strip()]
        return []

    def outcomes_list(self):
        if self.learning_outcomes:
            return [o.strip() for o in self.learning_outcomes.split('\n') if o.strip()]
        return []


class SkillCategory(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, blank=True, help_text='Font Awesome icon class e.g. fa-code')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name_plural = 'Skill Categories'

    def __str__(self):
        return self.name


class Skill(models.Model):
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True)
    category = models.CharField(
        max_length=100,
        default='Web Development',
        blank=True,
        help_text="e.g. AI & Machine Learning, Web Development, IoT & Embedded Systems, Academic Software"
    )
    tech_stack = models.CharField(max_length=300, help_text="Comma-separated technologies")
    description = models.TextField()
    key_features = models.TextField(blank=True, help_text="Key features (one per line)")
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    featured = models.BooleanField(default=False)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title

    def tech_list(self):
        return [t.strip() for t in self.tech_stack.split(',') if t.strip()]

    def features_list(self):
        if self.key_features:
            return [f.strip() for f in self.key_features.split('\n') if f.strip()]
        return []

    def get_image_url(self):
        if self.image:
            return self.image.url
        mapping = {
            'resume': 'images/projects/resume_ai.svg',
            'gunaso': 'images/projects/gunaso.svg',
            'speed': 'images/projects/traffic_iot.svg',
            'attendance': 'images/projects/attendance.svg',
            'bank': 'images/projects/banking.svg',
        }
        title_lower = self.title.lower()
        for key, path in mapping.items():
            if key in title_lower:
                return f'/static/{path}'
        return '/static/images/projects/project_default.svg'


class Certificate(models.Model):
    name = models.CharField(max_length=200)
    issuer = models.CharField(max_length=200)
    year = models.CharField(max_length=20)
    mode = models.CharField(max_length=100, blank=True)
    url = models.URLField(blank=True)

    def __str__(self):
        return f"{self.name} – {self.issuer}"


class Achievement(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=50, blank=True, help_text='Font Awesome icon class')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class Language(models.Model):
    name = models.CharField(max_length=100)
    level = models.CharField(max_length=100, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.CharField(max_length=300, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Contact Message'
        verbose_name_plural = 'Contact Messages'

    def __str__(self):
        return f"Message from {self.name} – {self.subject}"


class Resume(models.Model):
    title = models.CharField(max_length=120, default='Shahil B.K. - Resume')
    file = models.FileField(upload_to='resumes/', validators=[validate_pdf_file], help_text="Upload PDF resume (max 10 MB)")
    version = models.CharField(max_length=50, blank=True, help_text="e.g. v2025.1 or 7th Semester")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True, help_text="Active resume served for public download")
    notes = models.TextField(blank=True, help_text="Internal notes for this version")

    class Meta:
        ordering = ['-uploaded_at']
        verbose_name = 'Resume / CV'
        verbose_name_plural = 'Resumes / CVs'

    def __str__(self):
        status = " (Active)" if self.is_active else ""
        return f"{self.title}{status} - {self.uploaded_at.strftime('%Y-%m-%d')}"

    def save(self, *args, **kwargs):
        if self.is_active:
            # Mark all other resumes inactive
            Resume.objects.filter(is_active=True).exclude(pk=self.pk).update(is_active=False)
        super().save(*args, **kwargs)

    def file_size_mb(self):
        try:
            return f"{self.file.size / (1024 * 1024):.2f} MB"
        except Exception:
            return "N/A"


class SecurityTopic(models.Model):
    STATUS_CHOICES = [
        ('PLANNED', 'Planned'),
        ('LEARNING', 'Currently Learning'),
        ('PRACTICED', 'Practiced'),
        ('COMPLETED', 'Completed'),
    ]

    CATEGORY_CHOICES = [
        ('NETWORKING', 'Networking Fundamentals'),
        ('LINUX', 'Linux Fundamentals'),
        ('KALI', 'Kali Linux'),
        ('WEB_SEC', 'Web Application Security'),
        ('ETHICAL_HACKING', 'Ethical Hacking Fundamentals'),
        ('PENTESTING', 'Penetration Testing'),
        ('VULN_ASSESSMENT', 'Vulnerability Assessment'),
    ]

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description = models.TextField()
    key_concepts = models.TextField(help_text="Key concepts, one per line")
    tools_techniques = models.CharField(max_length=300, blank=True, help_text="Comma-separated tools/protocols")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='LEARNING')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'title']
        verbose_name_plural = 'Security Topics'

    def __str__(self):
        return f"{self.title} [{self.get_category_display()}] - {self.get_status_display()}"

    def concepts_list(self):
        if self.key_concepts:
            return [c.strip() for c in self.key_concepts.split('\n') if c.strip()]
        return []

    def tools_list(self):
        if self.tools_techniques:
            return [t.strip() for t in self.tools_techniques.split(',') if t.strip()]
        return []


class SecurityProject(models.Model):
    STATUS_CHOICES = [
        ('IDEA', 'Project Idea'),
        ('LEARNING', 'Learning Project'),
        ('IN_PROGRESS', 'In Progress'),
        ('COMPLETED', 'Completed'),
    ]

    title = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='IDEA')
    description = models.TextField()
    technologies = models.CharField(max_length=300, help_text="e.g. Python, Scapy, Socket, Hashlib")
    key_features = models.TextField(blank=True, help_text="Features or architecture ideas, one per line")
    github_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'title']
        verbose_name_plural = 'Security Projects'

    def __str__(self):
        return f"{self.title} ({self.get_status_display()})"

    def tech_list(self):
        if self.technologies:
            return [t.strip() for t in self.technologies.split(',') if t.strip()]
        return []

    def features_list(self):
        if self.key_features:
            return [f.strip() for f in self.key_features.split('\n') if f.strip()]
        return []


class LabExperience(models.Model):
    STATUS_CHOICES = [
        ('PLANNED', 'Planned'),
        ('LEARNING', 'Currently Learning'),
        ('PRACTICED', 'Practiced'),
        ('COMPLETED', 'Completed'),
    ]

    PLATFORM_CHOICES = [
        ('TryHackMe', 'TryHackMe'),
        ('Hack The Box', 'Hack The Box'),
        ('Local VM', 'Local Virtual Machine'),
        ('Vulnerable Practice App', 'Intentionally Vulnerable Practice Application'),
        ('Other', 'Other Authorized Environment'),
    ]

    lab_name = models.CharField(max_length=200)
    platform = models.CharField(max_length=50, choices=PLATFORM_CHOICES, default='TryHackMe')
    learning_objectives = models.TextField(help_text="Objectives of this authorized lab activity")
    tools_used = models.CharField(max_length=300, help_text="Comma-separated tools used")
    skills_practiced = models.TextField(help_text="Skills practiced in this lab, one per line")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='LEARNING')
    completion_date = models.CharField(max_length=50, blank=True, help_text="e.g. In Progress / Completed")
    writeup = models.TextField(blank=True, help_text="Summary write-up or authorized key findings")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'lab_name']
        verbose_name_plural = 'Lab Experiences'

    def __str__(self):
        return f"{self.lab_name} ({self.platform}) - {self.get_status_display()}"

    def tools_list(self):
        if self.tools_used:
            return [t.strip() for t in self.tools_used.split(',') if t.strip()]
        return []

    def skills_list(self):
        if self.skills_practiced:
            return [s.strip() for s in self.skills_practiced.split('\n') if s.strip()]
        return []



class BlogCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, default='fa-folder', blank=True, help_text="Font Awesome icon class e.g. fa-code")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = 'Blog Categories'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def post_count(self):
        return self.posts.filter(is_published=True).count()


class BlogPost(models.Model):
    title = models.CharField(max_length=250)
    slug = models.SlugField(max_length=280, unique=True, blank=True)
    summary = models.TextField(blank=True, help_text="Short excerpt for cards and SEO meta description")
    content = models.TextField(help_text="Full article content (supports HTML/markdown formatting)")
    thumbnail = models.ImageField(upload_to='blog/thumbnails/', blank=True, null=True)
    category = models.ForeignKey(BlogCategory, on_delete=models.SET_NULL, null=True, related_name='posts')
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='blog_posts')
    author_name = models.CharField(max_length=100, default='Shahil B.K.', blank=True)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    is_published = models.BooleanField(default=True, verbose_name="Published")
    is_featured = models.BooleanField(default=False, verbose_name="Featured")
    tags = models.CharField(max_length=250, blank=True, help_text="Comma-separated tags e.g. Django, Security, Python")
    custom_reading_time = models.PositiveIntegerField(blank=True, null=True, help_text="Override reading time in minutes (optional)")

    class Meta:
        ordering = ['-created_date']
        verbose_name_plural = 'Blog Posts'

    def __str__(self):
        return self.title

    @property
    def excerpt(self):
        return self.summary

    def get_tag_list(self):
        if not self.tags:
            return []
        return [t.strip() for t in self.tags.split(',') if t.strip()]

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            while BlogPost.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    @property
    def reading_time(self):
        if self.custom_reading_time:
            return self.custom_reading_time
        # Average reading speed ~200 words per minute
        word_count = len(self.content.split())
        return max(1, math.ceil(word_count / 200))

    def get_thumbnail_url(self):
        if self.thumbnail:
            return self.thumbnail.url
        category_slug = self.category.slug if self.category else 'general'
        mapping = {
            'python': 'images/blog/thumb_python.svg',
            'django': 'images/blog/thumb_django.svg',
            'web': 'images/blog/thumb_web.svg',
            'cyber': 'images/blog/thumb_cyber.svg',
            'ethical': 'images/blog/thumb_ethical.svg',
            'network': 'images/blog/thumb_network.svg',
            'project': 'images/blog/thumb_tutorials.svg',
            'tutorial': 'images/blog/thumb_tutorials.svg',
        }
        for key, path in mapping.items():
            if key in category_slug:
                return f'/static/{path}'
        return '/static/images/blog/thumb_default.svg'
