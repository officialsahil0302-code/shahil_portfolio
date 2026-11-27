import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio.settings')
django.setup()

from main.models import BlogCategory, BlogPost
from django.contrib.auth.models import User

admin_user = User.objects.filter(is_superuser=True).first()

# 1. Categories
BlogCategory.objects.all().delete()
categories_data = [
    {'name': 'Python Programming', 'slug': 'python-programming', 'icon': 'fab fa-python', 'order': 1, 'description': 'Python core programming, object-oriented design, algorithms, and practical scripting.'},
    {'name': 'Django Development', 'slug': 'django-development', 'icon': 'fas fa-server', 'order': 2, 'description': 'Full-stack web engineering using Django MVT framework, ORM queries, and backend architecture.'},
    {'name': 'Web Development', 'slug': 'web-development', 'icon': 'fas fa-globe', 'order': 3, 'description': 'Frontend and backend web technologies including HTML5, CSS3, JavaScript, PHP, and AJAX.'},
    {'name': 'Cybersecurity', 'slug': 'cybersecurity', 'icon': 'fas fa-shield-halved', 'order': 4, 'description': 'Defensive security, secure software architecture, risk mitigation, and security best practices.'},
    {'name': 'Ethical Hacking', 'slug': 'ethical-hacking', 'icon': 'fas fa-user-secret', 'order': 5, 'description': 'Authorized penetration testing concepts, vulnerability identification, and reconnaissance.'},
    {'name': 'Networking', 'slug': 'networking', 'icon': 'fas fa-network-wired', 'order': 6, 'description': 'Computer networking fundamentals, TCP/IP, OSI layers, routing, and packet analysis.'},
    {'name': 'Projects and Tutorials', 'slug': 'projects-and-tutorials', 'icon': 'fas fa-laptop-code', 'order': 7, 'description': 'Step-by-step technical walkthroughs and architectural breakdowns of practical projects.'},
]

cat_map = {}
for c in categories_data:
    obj = BlogCategory.objects.create(**c)
    cat_map[c['slug']] = obj
print('Categories seeded successfully.')

# 2. Authentic technical articles
BlogPost.objects.all().delete()
posts = [
    {
        'title': 'Building an AI-Powered Resume Screening System with Django and TF-IDF',
        'slug': 'building-ai-powered-resume-screening-system-django-tfidf',
        'category': cat_map['projects-and-tutorials'],
        'author': admin_user,
        'author_name': 'Shahil B.K.',
        'is_published': True,
        'is_featured': True,
        'summary': 'An architectural deep dive into designing a recruitment management web app that matches applicant resumes against job specifications using Python, Django, and NLP TF-IDF cosine similarity.',
        'tags': 'Django, Python, Machine Learning, TF-IDF, NLP',
        'content': '''<p class="lead">Manual resume screening for modern job vacancies can quickly become a bottleneck for recruitment teams. As part of my academic work in my Bachelor of Information Technology (BIT) programme, I designed and implemented the <strong>AI-Based Resume Screening System</strong> to assist recruiters with fast, objective initial screening while keeping humans in the loop for final hiring decisions.</p>

<h2>The Technical Architecture</h2>
<p>The system is architected as a full-stack Django web application following the Model-View-Template (MVT) design pattern. The core challenge involved converting unstructured PDF resume files into measurable vector representations that can be mathematically compared against vacancy requirements.</p>

<div class="code-snippet-box">
<pre><code class="language-python">from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import PyPDF2

def extract_text_from_pdf(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

def calculate_match_score(job_description, resume_text):
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform([job_description, resume_text])
    score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    return round(score * 100, 2)
</code></pre>
</div>

<h2>Why TF-IDF and Cosine Similarity?</h2>
<p><strong>Term Frequency-Inverse Document Frequency (TF-IDF)</strong> reflects how important a word is to a document relative to a corpus:</p>
<ul>
  <li><strong>Term Frequency (TF):</strong> Measures the frequency of a skill keyword (e.g. <em>Django</em>, <em>PostgreSQL</em>, <em>Docker</em>) in the applicant's resume.</li>
  <li><strong>Inverse Document Frequency (IDF):</strong> Decreases the weight of commonly used words across the corpus, elevating specialized domain terms.</li>
  <li><strong>Cosine Similarity:</strong> Measures the cosine of the angle between the two multi-dimensional TF-IDF vectors, yielding a normalized similarity percentage from 0% to 100%.</li>
</ul>

<h2>Skill Gap Analysis &amp; Ethical Considerations</h2>
<p>In addition to the raw mathematical score, the platform performs a keyword intersection analysis highlighting matched vs. missing qualifications. Crucially, the system is designed strictly as a <em>decision-support utility</em>: it highlights candidates for review rather than generating automated rejections, preventing algorithmic bias and ensuring human oversight.</p>''',
    },
    {
        'title': 'Essential Web Security Principles for Django Developers: Defending Against the OWASP Top 10',
        'slug': 'essential-web-security-principles-django-owasp-top-10',
        'category': cat_map['cybersecurity'],
        'author': admin_user,
        'author_name': 'Shahil B.K.',
        'is_published': True,
        'is_featured': True,
        'summary': 'Exploring how Django’s built-in security features defend against Cross-Site Scripting (XSS), CSRF, SQL Injection, and how to configure production-grade security headers.',
        'tags': 'Django, Security, OWASP, Web Security, CSRF',
        'content': '''<p class="lead">One of the greatest advantages of Django as a backend web framework is its security-first architectural design. Out of the box, Django provides robust defenses against many of the most prevalent vulnerabilities documented in the <strong>OWASP Top 10</strong>. Understanding how these protections operate enables developers to write resilient, attack-resistant applications.</p>

<h2>1. Cross-Site Request Forgery (CSRF) Protection</h2>
<p>CSRF attacks trick authenticated users into submitting unauthorized requests to a web application where they are currently authenticated. Django prevents this using the <code>CsrfViewMiddleware</code> and unique per-session cryptographic tokens.</p>

<div class="code-snippet-box">
<pre><code class="language-html">&lt;!-- Django CSRF Token Example in Forms --&gt;
&lt;form method="POST" action="{% url 'contact' %}"&gt;
  {% csrf_token %}
  &lt;input type="text" name="name" required&gt;
  &lt;button type="submit"&gt;Send Message&lt;/button&gt;
&lt;/form&gt;
</code></pre>
</div>

<h2>2. SQL Injection Defense Through Django ORM</h2>
<p>SQL Injection occurs when untrusted user input is concatenated directly into SQL query strings. Django's Object-Relational Mapper (ORM) avoids this by strictly separating SQL structure from data parameters:</p>

<div class="code-snippet-box">
<pre><code class="language-python"># SECURE: Django ORM parameterizes the query automatically
user = User.objects.filter(username=user_input)

# INSECURE: Avoid raw string formatting with queries
# User.objects.raw(f"SELECT * FROM auth_user WHERE username = '{user_input}'")
</code></pre>
</div>

<h2>3. Cross-Site Scripting (XSS) Mitigation</h2>
<p>By default, Django templates automatically HTML-escape all variables, converting sensitive characters such as <code>&lt;</code>, <code>&gt;</code>, and <code>&amp;</code> into safe HTML entities (<code>&amp;lt;</code>, <code>&amp;gt;</code>, <code>&amp;amp;</code>). Unless explicitly overridden with the <code>|safe</code> filter, untrusted JavaScript cannot be injected into client browsers.</p>

<h2>4. Recommended Production Security Settings</h2>
<p>When preparing Django for live deployment, enforce HTTPS and secure cookie handling in <code>settings.py</code>:</p>
<ul>
  <li><code>SESSION_COOKIE_SECURE = True</code>: Guarantees session cookies are transmitted solely over encrypted HTTPS connections.</li>
  <li><code>CSRF_COOKIE_SECURE = True</code>: Ensures CSRF cookies are never sent over unencrypted HTTP.</li>
  <li><code>SESSION_COOKIE_HTTPONLY = True</code>: Prevents client-side JavaScript from accessing session cookies via <code>document.cookie</code>.</li>
</ul>''',
    },
    {
        'title': 'Understanding Computer Network Protocols: Packet Analysis with Wireshark and the 3-Way Handshake',
        'slug': 'understanding-network-protocols-wireshark-tcp-handshake',
        'category': cat_map['networking'],
        'author': admin_user,
        'author_name': 'Shahil B.K.',
        'is_published': True,
        'is_featured': False,
        'summary': 'Deconstructing the foundational OSI and TCP/IP models, packet transmission mechanics, and analyzing TCP connection handshakes using Wireshark in an authorized local lab.',
        'tags': 'Networking, TCP/IP, Wireshark, Protocols',
        'content': '''<p class="lead">In cybersecurity, mastering computer networking fundamentals is indispensable. Every web request, database query, and security audit relies on underlying network protocols. In this guide, we examine the TCP three-way handshake and packet capture analysis using Wireshark.</p>

<h2>The OSI Model vs. TCP/IP Protocol Suite</h2>
<p>Network communication is structured hierarchically. When an application communicates over the internet, data traverses from Layer 7 (Application) down to Layer 1 (Physical), undergoing encapsulation at each step:</p>
<ol>
  <li><strong>Application Layer:</strong> HTTP, HTTPS, DNS, SSH, FTP</li>
  <li><strong>Transport Layer:</strong> TCP (Reliable, Connection-oriented), UDP (Fast, Connectionless)</li>
  <li><strong>Network Layer:</strong> IP Addressing (IPv4/IPv6), ICMP, Routing</li>
  <li><strong>Data Link Layer:</strong> MAC Addresses, Ethernet frames, ARP</li>
</ol>

<h2>The TCP 3-Way Handshake Explained</h2>
<p>Before any data can be transferred over a reliable TCP connection, a synchronized handshake must occur between client and server:</p>

<div class="code-snippet-box">
<pre><code class="language-text">Client                               Server
  |                                     |
  | -------- 1. SYN [Seq = X] --------&gt; |
  |                                     |
  | &lt;--- 2. SYN-ACK [Seq=Y, Ack=X+1] -- |
  |                                     |
  | -------- 3. ACK [Seq=X+1, Ack=Y+1]&gt; |
  |                                     |
  | === Established: Data Transfer ===  |
</code></pre>
</div>

<h2>Capturing Handshakes Ethically with Wireshark</h2>
<p>Inside an isolated virtual network or against <code>localhost</code>, filter for specific TCP traffic using Wireshark display filters:</p>
<div class="code-snippet-box">
<pre><code class="language-text"># Filter for TCP handshake packets on specific port
tcp.port == 8000 &amp;&amp; tcp.flags.syn == 1
</code></pre>
</div>
<p>Observing real packet flows reinforces theoretical knowledge and prepares security practitioners for deep network anomaly detection and intrusion monitoring.</p>''',
    },
    {
        'title': 'Mastering Linux Permissions and the Command Line for Cybersecurity Labs',
        'slug': 'mastering-linux-permissions-command-line-security-labs',
        'category': cat_map['ethical-hacking'],
        'author': admin_user,
        'author_name': 'Shahil B.K.',
        'is_published': True,
        'is_featured': False,
        'summary': 'A practical overview of the Linux Filesystem Hierarchy, POSIX permission bits (chmod, chown), process management, and core terminal commands for virtual security environments.',
        'tags': 'Linux, Permissions, Bash, Terminal, Security Labs',
        'content': '''<p class="lead">Linux powers the vast majority of web servers, cloud infrastructure, and security distributions (like Kali Linux). Achieving fluency in the Linux command line and understanding file permissions is a mandatory milestone for any aspiring cybersecurity professional.</p>

<h2>The Linux Filesystem Hierarchy Standard (FHS)</h2>
<p>Unlike Windows, Linux organizes everything as a single unified directory tree starting at the root (<code>/</code>):</p>
<ul>
  <li><code>/etc</code>: System-wide configuration files (e.g. <code>/etc/passwd</code>, <code>/etc/ssh/sshd_config</code>)</li>
  <li><code>/var/log</code>: Server and audit log files (crucial for defensive log analysis)</li>
  <li><code>/home</code>: User workspaces and home directories</li>
  <li><code>/bin</code> &amp; <code>/sbin</code>: Essential user binaries and system administrator binaries</li>
</ul>

<h2>Decoding POSIX Permission Strings</h2>
<p>Running <code>ls -l</code> reveals the 10-character permission string for each file:</p>

<div class="code-snippet-box">
<pre><code class="language-bash"># Example permission readout
-rwxr-xr-- 1 shahil developers 4096 Nov 27 12:00 scan_script.py
</code></pre>
</div>

<p>Breaking this down:</p>
<ul>
  <li>Position 1: File type (<code>-</code> for regular file, <code>d</code> for directory)</li>
  <li>Positions 2-4: Owner permissions (<code>rwx</code> = Read, Write, Execute = 4 + 2 + 1 = <strong>7</strong>)</li>
  <li>Positions 5-7: Group permissions (<code>r-x</code> = Read, Execute = 4 + 0 + 1 = <strong>5</strong>)</li>
  <li>Positions 8-10: Other/World permissions (<code>r--</code> = Read only = 4 + 0 + 0 = <strong>4</strong>)</li>
</ul>

<h2>Essential Security Utilities</h2>
<p>Frequently used shell utilities in authorized virtual machine environments:</p>
<div class="code-snippet-box">
<pre><code class="language-bash"># Find SUID binaries on a system
find / -perm -4000 -type f 2&gt;/dev/null

# Monitor active network connections and listening ports
ss -tulpn

# Inspect real-time process utilization
htop
</code></pre>
</div>
<p>Developing disciplined command-line habits in local sandbox environments guarantees precision, safety, and auditability during all technical investigations.</p>''',
    },
    {
        'title': 'Object-Oriented Programming in Python: Building Modular and Maintainable Applications',
        'slug': 'oop-python-modular-maintainable-applications',
        'category': cat_map['python-programming'],
        'author': admin_user,
        'author_name': 'Shahil B.K.',
        'is_published': True,
        'is_featured': False,
        'summary': 'Exploring classes, inheritance, encapsulation, and polymorphism in Python to structure scalable backend code and reusable utilities.',
        'tags': 'Python, OOP, Backend, Clean Code, Design Patterns',
        'content': '''<p class="lead">Object-Oriented Programming (OOP) is a foundational programming paradigm in Python. It provides the architectural blueprint for structuring complex applications, reducing code redundancy, and creating clean, reusable abstractions.</p>

<h2>Core Pillars of OOP</h2>
<p>In Python, everything is an object. Mastering the four pillars transforms how backend systems are structured:</p>
<ul>
  <li><strong>Encapsulation:</strong> Bundling state (data) and behavior (methods) while restricting direct outside access via private attributes (<code>_attribute</code> or <code>__attribute</code>).</li>
  <li><strong>Inheritance:</strong> Allowing specialized child classes to inherit attributes and methods from general base classes.</li>
  <li><strong>Polymorphism:</strong> Enabling different classes to respond to the same interface or method call in class-specific ways.</li>
  <li><strong>Abstraction:</strong> Hiding internal implementation complexity behind simple, declarative method signatures.</li>
</ul>

<h2>Practical Python OOP Implementation</h2>
<div class="code-snippet-box">
<pre><code class="language-python">class NetworkDevice:
    def __init__(self, hostname: str, ip_address: str):
        self.hostname = hostname
        self._ip_address = ip_address  # Encapsulated attribute
        self.is_reachable = False

    def check_health(self) -> dict:
        return {"device": self.hostname, "status": "Online" if self.is_reachable else "Offline"}

class ManagedSwitch(NetworkDevice):
    def __init__(self, hostname: str, ip_address: str, vlan_count: int):
        super().__init__(hostname, ip_address)
        self.vlan_count = vlan_count

    def check_health(self) -> dict:
        status = super().check_health()
        status["active_vlans"] = self.vlan_count
        return status
</code></pre>
</div>
<p>This pattern of class hierarchies is heavily utilized throughout Python frameworks such as Django, where views, models, and form classes inherit and override structured base functionality.</p>''',
    },
    {
        'title': 'Django ORM Optimization: Eliminating N+1 Queries with select_related and prefetch_related',
        'slug': 'django-orm-optimization-select-related-prefetch-related',
        'category': cat_map['django-development'],
        'author': admin_user,
        'author_name': 'Shahil B.K.',
        'is_published': True,
        'is_featured': False,
        'summary': 'A practical guide on analyzing SQL query execution in Django, diagnosing the dreaded N+1 database problem, and boosting backend throughput.',
        'tags': 'Django, ORM, Database, Performance, Python',
        'content': '''<p class="lead">Django’s Object-Relational Mapper (ORM) allows developers to write Pythonic database operations without hand-crafting SQL. However, without careful query planning, applications can inadvertently suffer from the infamous <strong>N+1 query bottleneck</strong>.</p>

<h2>The N+1 Query Problem Explained</h2>
<p>Consider rendering a list of 100 blog posts, each displaying its category name:</p>
<div class="code-snippet-box">
<pre><code class="language-python"># INNEFFICIENT: 1 query for posts + 100 queries for categories = 101 queries!
posts = BlogPost.objects.all()
for p in posts:
    print(p.category.name)
</code></pre>
</div>

<h2>The Fix: select_related vs. prefetch_related</h2>
<ul>
  <li><code>select_related()</code>: Works for <strong>single-valued relationships</strong> (ForeignKey and OneToOne). It performs a single SQL <code>JOIN</code> at the database level.</li>
  <li><code>prefetch_related()</code>: Works for <strong>multi-valued relationships</strong> (ManyToMany and reverse ForeignKey). It runs a separate query using <code>WHERE id IN (...)</code> and joins records in Python memory.</li>
</ul>

<div class="code-snippet-box">
<pre><code class="language-python"># OPTIMIZED: 1 single SQL JOIN query!
posts = BlogPost.objects.select_related('category', 'author').filter(is_published=True)
for p in posts:
    print(p.category.name)
</code></pre>
</div>

<p>Applying these query optimizations reduces database roundtrips by upwards of 90%, ensuring snappy response times even under heavy server loads.</p>''',
    },
    {
        'title': 'Building Interactive Web Frontends with Vanilla JavaScript, AJAX, and Django',
        'slug': 'interactive-web-frontends-vanilla-javascript-ajax-django',
        'category': cat_map['web-development'],
        'author': admin_user,
        'author_name': 'Shahil B.K.',
        'is_published': True,
        'is_featured': False,
        'summary': 'How to create seamless, asynchronous user experiences without full page reloads using the modern Fetch API, CSRF header authentication, and Django JsonResponse views.',
        'tags': 'Web Development, JavaScript, AJAX, Django, Frontend',
        'content': '''<p class="lead">Modern web applications demand fluid user experiences where forms submit, filters update, and data loads asynchronously without full page refreshes. Achieving this does not require heavy frontend frameworks—modern Vanilla JavaScript combined with Django’s robust backend provides high performance and low complexity.</p>

<h2>Asynchronous Requests with the Fetch API</h2>
<p>Modern browsers natively support the <code>fetch()</code> API. When transmitting POST or PUT data to a Django endpoint, security requires attaching the CSRF token in the request headers:</p>

<div class="code-snippet-box">
<pre><code class="language-javascript">async function submitContactForm(formData) {
  const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;
  
  try {
    const response = await fetch('/api/contact/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': csrfToken
      },
      body: JSON.stringify(formData)
    });
    
    const result = await response.json();
    return result;
  } catch (err) {
    console.error('Submission failed:', err);
  }
}
</code></pre>
</div>

<h2>Handling the Request in Django</h2>
<p>On the backend, inspect the request and respond with a structured <code>JsonResponse</code>:</p>

<div class="code-snippet-box">
<pre><code class="language-python">from django.http import JsonResponse
import json

def api_contact(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        # Process data securely...
        return JsonResponse({'status': 'success', 'message': 'Message received!'})
    return JsonResponse({'status': 'error', 'message': 'Invalid method'}, status=400)
</code></pre>
</div>
<p>This pattern provides lightning-fast UI responsiveness while retaining full server-side validation and database integrity.</p>''',
    },
]

for p in posts:
    BlogPost.objects.create(**p)
print('Blog Posts seeded successfully.')
