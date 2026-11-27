"""
Seed the database with Shahil B.K.'s CV data.
Run with: python manage.py shell < seed_data.py
OR: python manage.py runscript seed_data  (with django-extensions)
"""
import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio.settings')
django.setup()

from main.models import (
    Profile, Education, Experience, SkillCategory, Skill,
    Project, Certificate, Achievement, Language
)

# Clear existing data
Profile.objects.all().delete()
Education.objects.all().delete()
Experience.objects.all().delete()
SkillCategory.objects.all().delete()
Project.objects.all().delete()
Certificate.objects.all().delete()
Achievement.objects.all().delete()
Language.objects.all().delete()

# --- Profile ---
Profile.objects.create(
    name="Shahil B.K.",
    title="BIT Student | Python & Django Developer",
    email="officialsahil0302@gmail.com",
    phone="+977-9848225929",
    location="Kathmandu, Nepal",
    linkedin="https://www.linkedin.com/in/shahil-b-k-21aa09401/",
    github="https://github.com/",
    summary=(
        "Enthusiastic and dedicated IT student seeking an internship opportunity to gain "
        "practical industry experience and enhance technical skills. Have internship experience "
        "in Python and Django web development, with a strong interest in Cybersecurity and "
        "Ethical Hacking. Familiar with programming fundamentals, web application development, "
        "and database management. Passionate about learning network security, penetration testing, "
        "vulnerability assessment, and information security. A quick learner with good "
        "problem-solving and analytical skills, eager to learn from industry professionals."
    )
)
print("✅ Profile created")

# --- Education ---
edu_data = [
    {"institution": "Himalayan WhiteHouse International College", "degree": "Bachelor of Information Technology (BIT)", "field": "Information Technology", "location": "Putalisadak, Kathmandu", "start_year": "2021", "end_year": "Expected 2027", "current_semester": "7th Semester", "order": 1},
    {"institution": "School / College", "degree": "Higher Secondary Education (+2)", "field": "", "location": "Nepal", "start_year": "", "end_year": "Completed", "current_semester": "", "order": 2},
    {"institution": "School", "degree": "Secondary Education (SEE)", "field": "", "location": "Nepal", "start_year": "", "end_year": "Completed", "current_semester": "", "order": 3},
]
for e in edu_data:
    Education.objects.create(**e)
print("✅ Education created")

# --- Experience ---
Experience.objects.create(
    title="Python & Django Developer Intern",
    organization="",
    location="Kathmandu, Nepal",
    duration="Internship Completed",
    technologies="Python, Django, SQLite, MySQL, HTML5, CSS3, JavaScript, Git, REST APIs",
    responsibilities=(
        "Developed web application components and backend logic utilizing Python and Django MVT architecture.\n"
        "Implemented relational database models, migrations, and ORM query optimization.\n"
        "Designed and integrated responsive front-end templates with HTML, CSS, and dynamic JavaScript.\n"
        "Adhered to secure development practices including CSRF protection, input sanitization, and authentication mechanisms."
    ),
    skills_developed=(
        "Full-stack Python & Django web application development\n"
        "Relational database design, querying, and data persistence\n"
        "Security-first web architecture and vulnerability prevention\n"
        "Version control workflows and code management with Git/GitHub\n"
        "Effective technical problem-solving and software debugging"
    ),
    learning_outcomes=(
        "Acquired practical industry-standard knowledge of end-to-end web application development.\n"
        "Gained hands-on proficiency in building scalable, secure backend systems with Django.\n"
        "Developed a solid foundation connecting software engineering with cybersecurity concepts."
    ),
    order=1,
    is_current=False
)
print("✅ Experience created")

# --- Skills ---
skills_data = [
    {"name": "Programming Languages", "icon": "fa-code", "order": 1, "skills": ["Python", "Java", "C", "C++", "JavaScript"]},
    {"name": "Web Development", "icon": "fa-globe", "order": 2, "skills": ["HTML", "CSS", "Django", "PHP", "AJAX"]},
    {"name": "Databases", "icon": "fa-database", "order": 3, "skills": ["SQLite", "MySQL"]},
    {"name": "Development Tools", "icon": "fa-tools", "order": 4, "skills": ["Git", "GitHub", "REST APIs"]},
    {"name": "Cybersecurity Interests", "icon": "fa-shield-halved", "order": 5, "skills": ["Cybersecurity", "Ethical Hacking", "Network Security", "Penetration Testing", "Vulnerability Assessment"]},
]
for cat in skills_data:
    skill_names = cat.pop("skills")
    obj = SkillCategory.objects.create(**cat)
    for s in skill_names:
        Skill.objects.create(category=obj, name=s)
print("✅ Skills created")

# --- Projects ---
projects_data = [
    {
        "title": "AI-Based Resume Screening System",
        "subtitle": "Recruitment Management System",
        "category": "AI & Machine Learning",
        "tech_stack": "Django, Python, NLP, TF-IDF, SQLite, HTML/CSS",
        "description": (
            "Developed a web-based recruitment management system for publishing vacancies, "
            "receiving applications and managing applicant resumes. Implemented PDF resume text "
            "extraction and TF-IDF with cosine similarity to compare resumes against job requirements. "
            "Displayed similarity percentages, matched/missing skills, and qualification/experience "
            "indicators to support recruiters' initial screening. The system provides screening "
            "support; the final recruitment decision remains with the recruiter."
        ),
        "key_features": (
            "Automated PDF resume text extraction and preprocessing\n"
            "TF-IDF vectorization with cosine similarity matching engine\n"
            "Side-by-side display of matched and missing skill indicators\n"
            "Recruiter portal for vacancy posting, application review, and filtering\n"
            "Human-in-the-loop screening support ensuring fair evaluation"
        ),
        "github_url": "https://github.com/officialsahil0302-code",
        "live_url": "",
        "order": 1, "featured": True,
    },
    {
        "title": "GUNASO-MP (गुनासो अनुगमन, व्यवस्थापन तथा समाधान प्रणाली)",
        "subtitle": "Public Grievance Management System",
        "category": "Web Development",
        "tech_stack": "PHP, MySQL, HTML, CSS, JavaScript, AJAX",
        "description": (
            "Developed a web-based public grievance management system allowing citizens to submit "
            "issues and track resolution progress directed toward elected representatives. "
            "Structured MySQL relational persistence and asynchronous client interactions using AJAX."
        ),
        "key_features": (
            "Citizen issue submission portal with category classification\n"
            "Real-time grievance tracking powered by asynchronous AJAX calls\n"
            "Representative dashboard for status updates and ticket assignment\n"
            "Relational MySQL database schema with audit history\n"
            "Bilingual user interface supporting Nepali and English"
        ),
        "github_url": "https://github.com/officialsahil0302-code",
        "live_url": "",
        "order": 2, "featured": True,
    },
    {
        "title": "Speed Detection & Traffic Challan Automation System",
        "subtitle": "IoT Prototype",
        "category": "IoT & Embedded Systems",
        "tech_stack": "Arduino, Sensors, C++, Circuit Design",
        "description": (
            "Built an academic IoT prototype exploring vehicle speed detection and automated "
            "challan trigger logic using Arduino and sensors."
        ),
        "key_features": (
            "Time-of-flight speed calculation algorithm via ultrasonic sensors\n"
            "Configurable speed threshold breach trigger\n"
            "Automated challan generation event simulation\n"
            "Serial monitor output and real-time speed logging\n"
            "Hardware breadboard circuit architecture and signal filtering"
        ),
        "github_url": "https://github.com/officialsahil0302-code",
        "live_url": "",
        "order": 3, "featured": True,
    },
    {
        "title": "Attendance Management System",
        "subtitle": "Academic Project",
        "category": "Academic Software",
        "tech_stack": "Java, Swing GUI, MySQL, JDBC",
        "description": (
            "Developed an academic application for tracking student attendance and managing "
            "attendance records."
        ),
        "key_features": (
            "Student and faculty profile management modules\n"
            "Daily attendance marking with present/absent/leave status\n"
            "Attendance percentage calculator with low-threshold alerts\n"
            "Course-wise and student-wise reporting tools\n"
            "Interactive desktop user interface built with Java Swing"
        ),
        "github_url": "https://github.com/officialsahil0302-code",
        "live_url": "",
        "order": 4, "featured": False,
    },
    {
        "title": "Bank Management Systems",
        "subtitle": "Academic Projects (C & C++)",
        "category": "Academic Software",
        "tech_stack": "C, C++, OOP, File Handling",
        "description": (
            "Built console banking applications supporting core account operations and file "
            "persistence via C file handling and C++ OOP stream file handling."
        ),
        "key_features": (
            "Account creation, balance enquiry, deposit, and withdrawal routines\n"
            "Persistent storage using binary file handling in C and fstream in C++\n"
            "Object-oriented class design with data encapsulation in C++\n"
            "Account number validation and transaction safety checks\n"
            "Menu-driven terminal interface with input verification"
        ),
        "github_url": "https://github.com/officialsahil0302-code",
        "live_url": "",
        "order": 5, "featured": False,
    },
]
for p in projects_data:
    Project.objects.create(**p)
print("✅ Projects created")

# --- Certifications ---
certs_data = [
    {"name": "Python with Django", "issuer": "codeIT", "year": "2025", "mode": "Online"},
    {"name": "Python", "issuer": "codeIT", "year": "2025", "mode": "Online"},
]
for c in certs_data:
    Certificate.objects.create(**c)
print("✅ Certifications created")

# --- Achievements ---
achievements_data = [
    {
        "title": "Sankalpa Hackathon – Team Organizer",
        "description": "Led event coordination, scheduling, judging logistics, and team support across a 3-day hackathon with 60 participants in 15 teams.",
        "icon": "fa-trophy",
        "order": 1,
    },
    {
        "title": "Drone Workshop – Organizer & Coordinator",
        "description": "Coordinated a hands-on workshop covering UAV mechanics, flight hardware, sensors, and live flight demonstrations.",
        "icon": "fa-helicopter",
        "order": 2,
    },
]
for a in achievements_data:
    Achievement.objects.create(**a)
print("✅ Achievements created")

# --- Languages ---
languages_data = [
    {"name": "English", "level": "Professional", "order": 1},
    {"name": "Nepali", "level": "Native", "order": 2},
    {"name": "Hindi", "level": "Conversational", "order": 3},
]
for l in languages_data:
    Language.objects.create(**l)
print("✅ Languages created")

print("\n🎉 All data seeded successfully!")
