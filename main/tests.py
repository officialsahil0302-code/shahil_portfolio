from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.exceptions import ValidationError
from main.models import (
    Profile, Education, Experience, SkillCategory, Skill,
    Project, Certificate, Contact, SecurityTopic, SecurityProject,
    LabExperience, BlogCategory, BlogPost, Resume, validate_pdf_file
)
from main.forms import ContactForm


class URLAccessibilityTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.author = User.objects.create_user(
            username='shahil',
            email='shahil@example.com',
            first_name='Shahil',
            last_name='B.K.'
        )
        self.category = BlogCategory.objects.create(name="Cybersecurity", slug="cybersecurity")
        self.blog = BlogPost.objects.create(
            title="Introduction to Web Security",
            slug="introduction-to-web-security",
            category=self.category,
            author=self.author,
            content="Detailed tutorial on web app security.",
            is_published=True
        )
        self.project = Project.objects.create(
            title="AI Resume Screening",
            description="Testing AI parser",
            tech_stack="Python, Django",
            category="AI / ML"
        )

    def test_public_pages_status_codes(self):
        urls = [
            reverse('home'),
            reverse('about'),
            reverse('skills'),
            reverse('projects'),
            reverse('cybersecurity'),
            reverse('certifications'),
            reverse('blog_list'),
            reverse('contact'),
            reverse('global_search'),
            reverse('robots_txt'),
            reverse('django.contrib.sitemaps.views.sitemap'),
        ]
        for url in urls:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200, f"Failed accessing {url}")

    def test_project_detail_view(self):
        url = reverse('project_detail', kwargs={'pk': self.project.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "AI Resume Screening")

    def test_blog_detail_view(self):
        url = reverse('blog_detail', kwargs={'slug': self.blog.slug})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Introduction to Web Security")

    def test_cv_download_fallback(self):
        url = reverse('download_cv')
        response = self.client.get(url)
        # Returns either the downloaded PDF or the unavailable page if missing
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'application/pdf')
        self.assertIn('Shahil_BK_Resume.pdf', response['Content-Disposition'])


class ModelOperationsTestCase(TestCase):
    def setUp(self):
        self.category = BlogCategory.objects.create(name="Networking", slug="networking")

    def test_blog_post_slug_and_reading_time(self):
        long_content = "Word " * 500
        post = BlogPost.objects.create(
            title="Advanced Network Protocols",
            category=self.category,
            content=long_content,
            is_published=True
        )
        self.assertEqual(post.slug, "advanced-network-protocols")
        self.assertGreaterEqual(post.reading_time, 2)

    def test_resume_single_active_constraint(self):
        dummy_pdf_content = b"%PDF-1.4\n1 0 obj\n<<>>\nendobj\ntrailer\n<<>>\n%%EOF"
        pdf1 = SimpleUploadedFile("resume1.pdf", dummy_pdf_content, content_type="application/pdf")
        pdf2 = SimpleUploadedFile("resume2.pdf", dummy_pdf_content, content_type="application/pdf")

        r1 = Resume.objects.create(title="CV 1", file=pdf1, is_active=True)
        r2 = Resume.objects.create(title="CV 2", file=pdf2, is_active=True)

        r1.refresh_from_db()
        self.assertFalse(r1.is_active)
        self.assertTrue(r2.is_active)


class FormValidationTestCase(TestCase):
    def test_contact_form_valid(self):
        form_data = {
            'name': 'John Doe',
            'email': 'john@example.com',
            'subject': 'Inquiry regarding collaboration',
            'message': 'Hello Shahil, I would love to connect with you regarding a project.',
            'website_hp': ''  # honeypot empty
        }
        form = ContactForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_contact_form_invalid_email(self):
        form_data = {
            'name': 'John Doe',
            'email': 'not-an-email',
            'subject': 'Inquiry',
            'message': 'Hello Shahil, test message.',
            'website_hp': ''
        }
        form = ContactForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)

    def test_contact_form_honeypot_spam(self):
        form_data = {
            'name': 'Spam Bot',
            'email': 'bot@example.com',
            'subject': 'Spam subject',
            'message': 'Buy this product right now!',
            'website_hp': 'http://spamsite.com'  # honeypot filled
        }
        form = ContactForm(data=form_data)
        self.assertFalse(form.is_valid())


class AdminAuthenticationTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.superuser = User.objects.create_superuser(
            username='testadmin',
            email='admin@example.com',
            password='TestPassword123!'
        )
        self.regular_user = User.objects.create_user(
            username='testuser',
            email='user@example.com',
            password='TestPassword123!'
        )

    def test_admin_login_success(self):
        response = self.client.post('/admin/login/', {
            'username': 'testadmin',
            'password': 'TestPassword123!'
        })
        self.assertEqual(response.status_code, 302)
        response = self.client.get('/admin/')
        self.assertEqual(response.status_code, 200)

    def test_admin_login_invalid_password(self):
        response = self.client.post('/admin/login/', {
            'username': 'testadmin',
            'password': 'WrongPassword123!'
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Please enter the correct username and password")

    def test_non_staff_cannot_access_admin(self):
        self.client.login(username='testuser', password='TestPassword123!')
        response = self.client.get('/admin/')
        self.assertNotEqual(response.status_code, 200)


class SecurityBehaviorTestCase(TestCase):
    def test_pdf_validator_accepts_valid_pdf_signature(self):
        valid_pdf = SimpleUploadedFile("sample.pdf", b"%PDF-1.5 test content", content_type="application/pdf")
        try:
            validate_pdf_file(valid_pdf)
        except ValidationError:
            self.fail("validate_pdf_file raised ValidationError unexpectedly for valid header!")

    def test_pdf_validator_rejects_non_pdf(self):
        fake_pdf = SimpleUploadedFile("malicious.exe", b"MZ\x90\x00\x03\x00\x00\x00", content_type="application/x-dosexec")
        with self.assertRaises(ValidationError):
            validate_pdf_file(fake_pdf)
