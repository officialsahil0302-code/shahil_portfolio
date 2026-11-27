from django.conf import settings
from .models import Profile, Resume

def site_settings(request):
    """Context processor supplying global portfolio metadata and flags."""
    profile = Profile.objects.first()
    has_active_resume = Resume.objects.filter(is_active=True).exists() or (profile and bool(profile.resume_file if hasattr(profile, 'resume_file') else False))
    return {
        'SITE_URL': getattr(settings, 'SITE_URL', 'http://127.0.0.1:8000'),
        'GLOBAL_PROFILE': profile,
        'HAS_RESUME': has_active_resume,
    }
