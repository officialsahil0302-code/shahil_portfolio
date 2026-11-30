from django.contrib import admin
from django.utils.html import format_html
from .models import (
    Profile, Education, Experience, SkillCategory, Skill,
    Project, Certificate, Achievement, Language, Contact,
    SecurityTopic, SecurityProject, LabExperience,
    BlogCategory, BlogPost, Resume
)

# Custom Admin Site Branding
admin.site.site_header = "Shahil B.K. Portfolio Administration"
admin.site.site_title = "Shahil B.K. Admin Portal"
admin.site.index_title = "Portfolio & Cybersecurity Management System"


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ['title', 'version', 'uploaded_at', 'is_active', 'file_size_display', 'download_link']
    list_editable = ['is_active']
    list_filter = ['is_active', 'uploaded_at']
    search_fields = ['title', 'version', 'notes']

    def file_size_display(self, obj):
        return obj.file_size_mb()
    file_size_display.short_description = "File Size"

    def download_link(self, obj):
        if obj.file:
            return format_html('<a href="{}" target="_blank" class="button" style="padding:3px 8px;font-size:11px;">View PDF</a>', obj.file.url)
        return "-"
    download_link.short_description = "Action"


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'email', 'phone', 'image_preview']
    readonly_fields = ['image_preview']

    def image_preview(self, obj):
        if obj.profile_image:
            return format_html(
                '<img src="{}" style="width: 50px; height: 50px; object-fit: cover; border-radius: 50%; border: 2px solid #8B5CF6;" />',
                obj.profile_image.url
            )
        return format_html('<span style="color: #999;">No image</span>')
    image_preview.short_description = "Photo Preview"


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ['institution', 'degree', 'current_semester', 'start_year', 'end_year', 'order']
    list_editable = ['order', 'current_semester']


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['title', 'organization', 'duration', 'order', 'is_current']
    list_editable = ['order', 'is_current']
    search_fields = ['title', 'organization', 'technologies']


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon', 'order']
    list_editable = ['order']
    inlines = [SkillInline]


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'tech_stack', 'featured', 'order']
    list_editable = ['featured', 'order']
    list_filter = ['category', 'featured']
    search_fields = ['title', 'subtitle', 'tech_stack', 'description', 'category']


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ['name', 'issuer', 'year', 'mode']


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ['title', 'order']
    list_editable = ['order']


@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ['name', 'level', 'order']
    list_editable = ['order']


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'created_at', 'ip_address', 'read']
    list_editable = ['read']
    list_filter = ['read', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message', 'ip_address']
    readonly_fields = ['name', 'email', 'subject', 'message', 'ip_address', 'user_agent', 'created_at']
    date_hierarchy = 'created_at'
    actions = ['mark_as_read', 'mark_as_unread']

    def mark_as_read(self, request, queryset):
        queryset.update(read=True)
    mark_as_read.short_description = "Mark selected messages as read"

    def mark_as_unread(self, request, queryset):
        queryset.update(read=False)
    mark_as_unread.short_description = "Mark selected messages as unread"


@admin.register(SecurityTopic)
class SecurityTopicAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'status', 'order']
    list_editable = ['status', 'order']
    list_filter = ['category', 'status']
    search_fields = ['title', 'description', 'tools_techniques']


@admin.register(SecurityProject)
class SecurityProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'status', 'technologies', 'order']
    list_editable = ['status', 'order']
    list_filter = ['status']
    search_fields = ['title', 'description', 'technologies']


@admin.register(LabExperience)
class LabExperienceAdmin(admin.ModelAdmin):
    list_display = ['lab_name', 'platform', 'status', 'completion_date', 'order']
    list_editable = ['status', 'order']
    list_filter = ['platform', 'status']
    search_fields = ['lab_name', 'learning_objectives', 'tools_used']


@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'icon', 'order', 'post_count']
    list_editable = ['order']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'author_name', 'created_date', 'is_published', 'is_featured', 'reading_time']
    list_editable = ['is_published', 'is_featured']
    list_filter = ['category', 'is_published', 'is_featured', 'created_date']
    search_fields = ['title', 'summary', 'content']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'created_date'
    fieldsets = [
        ('Article Details', {
            'fields': ['title', 'slug', 'category', 'author', 'author_name', 'summary']
        }),
        ('Content & Media', {
            'fields': ['content', 'thumbnail']
        }),
        ('Publication & Visibility', {
            'fields': ['is_published', 'is_featured', 'custom_reading_time']
        }),
    ]
