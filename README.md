# Shahil B.K. — Django Portfolio

A personal portfolio website built with **Python + Django** based on the CV of Shahil B.K.

## 🚀 Quick Start

```bash
# 1. Navigate to the project
cd C:\Users\khanb\.gemini\antigravity\scratch\shahil_portfolio

# 2. Install dependencies
pip install django pillow

# 3. Apply migrations
python manage.py migrate

# 4. Seed CV data
python seed_data.py

# 5. Create admin superuser
python manage.py createsuperuser

# 6. Run the server
python manage.py runserver
```

Then open → http://127.0.0.1:8000/

Admin panel → http://127.0.0.1:8000/admin/

---

## 📂 Project Structure

```
shahil_portfolio/
├── portfolio/           # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── main/                # Main app
│   ├── models.py        # Data models
│   ├── views.py         # Page views
│   ├── urls.py          # URL routing
│   ├── forms.py         # Contact form
│   ├── admin.py         # Admin registration
│   └── templates/main/  # HTML templates
│       ├── base.html
│       ├── home.html
│       ├── about.html
│       ├── skills.html
│       ├── projects.html
│       ├── certifications.html
│       └── contact.html
├── static/css/style.css # Custom CSS (dark theme)
├── seed_data.py         # Pre-populates DB from CV
└── manage.py
```

## 🌐 Pages

| URL | Page |
|-----|------|
| `/` | Home — Hero, featured projects, skills snapshot |
| `/about/` | About — Summary, education timeline, languages |
| `/skills/` | Skills — Full tech stack grid |
| `/projects/` | Projects — All academic & personal projects |
| `/certifications/` | Achievements & certifications |
| `/contact/` | Contact form + social links |
| `/admin/` | Django admin panel |

## 🎨 Design

- **Dark theme** with purple/teal accent palette
- **Scroll animations** via IntersectionObserver
- **Typewriter** effect on hero section
- **Responsive** (mobile hamburger menu)
- **Font Awesome** icons + Google Fonts (Inter, Fira Code)
