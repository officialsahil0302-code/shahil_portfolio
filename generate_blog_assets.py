import os

SVG_DIR = r"d:\antigravity\shahil_portfolio\shahil_portfolio\static\images\blog"
os.makedirs(SVG_DIR, exist_ok=True)

svgs = {
    "thumb_django.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="800" height="450">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0c0d1b"/>
      <stop offset="50%" stop-color="#141933"/>
      <stop offset="100%" stop-color="#08080f"/>
    </linearGradient>
    <linearGradient id="primary" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#8B5CF6"/>
      <stop offset="100%" stop-color="#06B6D4"/>
    </linearGradient>
    <linearGradient id="accent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#10B981"/>
      <stop offset="100%" stop-color="#059669"/>
    </linearGradient>
  </defs>
  <rect width="800" height="450" fill="url(#bg)"/>
  <circle cx="700" cy="80" r="140" fill="#8B5CF6" opacity="0.08" filter="blur(40px)"/>
  <circle cx="120" cy="360" r="160" fill="#06B6D4" opacity="0.08" filter="blur(50px)"/>
  
  <!-- Grid overlay -->
  <g stroke="#ffffff" stroke-opacity="0.04" stroke-width="1">
    <line x1="100" y1="0" x2="100" y2="450"/>
    <line x1="200" y1="0" x2="200" y2="450"/>
    <line x1="300" y1="0" x2="300" y2="450"/>
    <line x1="400" y1="0" x2="400" y2="450"/>
    <line x1="500" y1="0" x2="500" y2="450"/>
    <line x1="600" y1="0" x2="600" y2="450"/>
    <line x1="700" y1="0" x2="700" y2="450"/>
    <line x1="0" y1="90" x2="800" y2="90"/>
    <line x1="0" y1="180" x2="800" y2="180"/>
    <line x1="0" y1="270" x2="800" y2="270"/>
    <line x1="0" y1="360" x2="800" y2="360"/>
  </g>

  <!-- Code Window / Terminal Card -->
  <rect x="150" y="70" width="500" height="300" rx="14" fill="#11111B" stroke="#8B5CF6" stroke-width="1.5" stroke-opacity="0.4"/>
  <!-- Top bar -->
  <rect x="150" y="70" width="500" height="40" rx="14" fill="#181825"/>
  <rect x="150" y="96" width="500" height="14" fill="#181825"/>
  <circle cx="175" cy="90" r="5" fill="#EF4444"/>
  <circle cx="195" cy="90" r="5" fill="#F59E0B"/>
  <circle cx="215" cy="90" r="5" fill="#10B981"/>
  <text x="400" y="95" fill="#A1A1AA" font-family="'Fira Code', monospace" font-size="12" text-anchor="middle">django_security_hardening.py</text>

  <!-- Code content -->
  <text x="180" y="145" fill="#8B5CF6" font-family="'Fira Code', monospace" font-size="14" font-weight="bold">SECURE_SSL_REDIRECT = <tspan fill="#10B981">True</tspan></text>
  <text x="180" y="175" fill="#8B5CF6" font-family="'Fira Code', monospace" font-size="14" font-weight="bold">SESSION_COOKIE_SECURE = <tspan fill="#10B981">True</tspan></text>
  <text x="180" y="205" fill="#8B5CF6" font-family="'Fira Code', monospace" font-size="14" font-weight="bold">CSRF_COOKIE_HTTPONLY = <tspan fill="#10B981">True</tspan></text>
  <text x="180" y="235" fill="#A1A1AA" font-family="'Fira Code', monospace" font-size="13"># Production Security Audit: 0 Vulnerabilities</text>
  <rect x="180" y="260" width="440" height="40" rx="8" fill="#1f1d36" stroke="#06B6D4" stroke-width="1" stroke-opacity="0.5"/>
  <text x="200" y="285" fill="#06B6D4" font-family="'Fira Code', monospace" font-size="13">[DJANGO-CHECK] System check identified no issues (0 silenced).</text>

  <!-- Badge -->
  <rect x="310" y="330" width="180" height="30" rx="15" fill="url(#primary)"/>
  <text x="400" y="350" fill="#FFFFFF" font-family="'Inter', sans-serif" font-size="12" font-weight="700" text-anchor="middle">DJANGO PRODUCTION</text>
</svg>''',

    "thumb_cyber.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="800" height="450">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#08080f"/>
      <stop offset="60%" stop-color="#111124"/>
      <stop offset="100%" stop-color="#050508"/>
    </linearGradient>
    <linearGradient id="shieldGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#8B5CF6"/>
      <stop offset="100%" stop-color="#06B6D4"/>
    </linearGradient>
  </defs>
  <rect width="800" height="450" fill="url(#bg)"/>
  
  <!-- Glowing radar rings -->
  <circle cx="400" cy="225" r="180" fill="none" stroke="#8B5CF6" stroke-width="1" stroke-opacity="0.15"/>
  <circle cx="400" cy="225" r="120" fill="none" stroke="#06B6D4" stroke-width="1" stroke-opacity="0.25" stroke-dasharray="8 4"/>
  <circle cx="400" cy="225" r="60" fill="none" stroke="#8B5CF6" stroke-width="1" stroke-opacity="0.35"/>

  <!-- Shield Icon -->
  <path d="M400 90 L490 140 V230 C490 290 400 350 400 350 C400 350 310 290 310 230 V140 Z" fill="#18182b" stroke="url(#shieldGrad)" stroke-width="4"/>
  
  <!-- Lock Core -->
  <rect x="375" y="200" width="50" height="40" rx="6" fill="url(#shieldGrad)"/>
  <path d="M385 200 V185 C385 176 415 176 415 185 V200" fill="none" stroke="#FFFFFF" stroke-width="4"/>
  <circle cx="400" cy="216" r="4" fill="#08080F"/>
  <line x1="400" y1="220" x2="400" y2="230" stroke="#08080F" stroke-width="3"/>

  <!-- Hexagons / Nodes -->
  <polygon points="200,140 220,150 220,175 200,185 180,175 180,150" fill="#181825" stroke="#8B5CF6" stroke-width="1.5"/>
  <text x="200" y="167" fill="#06B6D4" font-family="'Fira Code', monospace" font-size="10" text-anchor="middle">RECON</text>

  <polygon points="600,140 620,150 620,175 600,185 580,175 580,150" fill="#181825" stroke="#8B5CF6" stroke-width="1.5"/>
  <text x="600" y="167" fill="#10B981" font-family="'Fira Code', monospace" font-size="10" text-anchor="middle">DEFEND</text>

  <polygon points="200,300 220,310 220,335 200,345 180,335 180,310" fill="#181825" stroke="#06B6D4" stroke-width="1.5"/>
  <text x="200" y="327" fill="#8B5CF6" font-family="'Fira Code', monospace" font-size="10" text-anchor="middle">AUDIT</text>

  <polygon points="600,300 620,310 620,335 600,345 580,335 580,310" fill="#181825" stroke="#06B6D4" stroke-width="1.5"/>
  <text x="600" y="327" fill="#EC4899" font-family="'Fira Code', monospace" font-size="10" text-anchor="middle">EXPLOIT</text>

  <!-- Connectors -->
  <line x1="220" y1="162" x2="310" y2="180" stroke="#8B5CF6" stroke-width="1" stroke-opacity="0.4" stroke-dasharray="4 4"/>
  <line x1="580" y1="162" x2="490" y2="180" stroke="#06B6D4" stroke-width="1" stroke-opacity="0.4" stroke-dasharray="4 4"/>

  <!-- Footer Tagline -->
  <text x="400" y="405" fill="#A1A1AA" font-family="'Inter', sans-serif" font-size="14" letter-spacing="2" text-anchor="middle">CYBER DEFENSE &amp; SECURITY ARCHITECTURE</text>
</svg>''',

    "thumb_python.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="800" height="450">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0a0a14"/>
      <stop offset="100%" stop-color="#121324"/>
    </linearGradient>
    <linearGradient id="pyYellow" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FCD34D"/>
      <stop offset="100%" stop-color="#F59E0B"/>
    </linearGradient>
    <linearGradient id="pyBlue" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="100%" stop-color="#0284C7"/>
    </linearGradient>
  </defs>
  <rect width="800" height="450" fill="url(#bg)"/>

  <!-- Terminal window -->
  <rect x="140" y="60" width="520" height="320" rx="12" fill="#0f111a" stroke="#8B5CF6" stroke-width="1.5" stroke-opacity="0.4"/>
  <rect x="140" y="60" width="520" height="38" rx="12" fill="#161824"/>
  <rect x="140" y="86" width="520" height="12" fill="#161824"/>
  <circle cx="165" cy="79" r="5" fill="#EF4444"/>
  <circle cx="183" cy="79" r="5" fill="#F59E0B"/>
  <circle cx="201" cy="79" r="5" fill="#10B981"/>
  <text x="400" y="84" fill="#A1A1AA" font-family="'Fira Code', monospace" font-size="12" text-anchor="middle">port_scanner.py — Python 3.11</text>

  <text x="170" y="135" fill="#06B6D4" font-family="'Fira Code', monospace" font-size="13">&gt;&gt;&gt; import socket, concurrent.futures</text>
  <text x="170" y="165" fill="#A1A1AA" font-family="'Fira Code', monospace" font-size="13">&gt;&gt;&gt; def probe_port(host, port):</text>
  <text x="170" y="195" fill="#8B5CF6" font-family="'Fira Code', monospace" font-size="13">...     s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)</text>
  <text x="170" y="225" fill="#8B5CF6" font-family="'Fira Code', monospace" font-size="13">...     return s.connect_ex((host, port)) == 0</text>
  <text x="170" y="260" fill="#10B981" font-family="'Fira Code', monospace" font-size="13">[+] Discovered open port: 80 (HTTP)</text>
  <text x="170" y="285" fill="#10B981" font-family="'Fira Code', monospace" font-size="13">[+] Discovered open port: 443 (HTTPS)</text>
  <text x="170" y="310" fill="#10B981" font-family="'Fira Code', monospace" font-size="13">[+] Discovered open port: 8000 (Django Dev)</text>

  <!-- Tag pill -->
  <rect x="290" y="340" width="220" height="28" rx="14" fill="#1e1b4b" stroke="#8B5CF6" stroke-width="1"/>
  <text x="400" y="358" fill="#C4B5FD" font-family="'Inter', sans-serif" font-size="11" font-weight="700" text-anchor="middle">PYTHON &amp; AUTOMATION TOOLING</text>
</svg>''',

    "thumb_network.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="800" height="450">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#08080f"/>
      <stop offset="100%" stop-color="#101426"/>
    </linearGradient>
  </defs>
  <rect width="800" height="450" fill="url(#bg)"/>

  <!-- Network Nodes & Topology -->
  <g stroke="#8B5CF6" stroke-width="2" opacity="0.6">
    <line x1="400" y1="120" x2="220" y2="240"/>
    <line x1="400" y1="120" x2="580" y2="240"/>
    <line x1="220" y1="240" x2="300" y2="350"/>
    <line x1="220" y1="240" x2="150" y2="350"/>
    <line x1="580" y1="240" x2="500" y2="350"/>
    <line x1="580" y1="240" x2="650" y2="350"/>
    <line x1="300" y1="350" x2="500" y2="350" stroke-dasharray="6 4" stroke="#06B6D4"/>
  </g>

  <!-- Core Router Node -->
  <circle cx="400" cy="120" r="32" fill="#1e1e38" stroke="#8B5CF6" stroke-width="3"/>
  <text x="400" y="125" fill="#8B5CF6" font-family="'Fira Code', monospace" font-size="11" font-weight="bold" text-anchor="middle">ROUTER</text>

  <!-- Switch 1 -->
  <circle cx="220" cy="240" r="28" fill="#192338" stroke="#06B6D4" stroke-width="2.5"/>
  <text x="220" y="244" fill="#06B6D4" font-family="'Fira Code', monospace" font-size="10" font-weight="bold" text-anchor="middle">SW-01</text>

  <!-- Switch 2 -->
  <circle cx="580" cy="240" r="28" fill="#192338" stroke="#06B6D4" stroke-width="2.5"/>
  <text x="580" y="244" fill="#06B6D4" font-family="'Fira Code', monospace" font-size="10" font-weight="bold" text-anchor="middle">SW-02</text>

  <!-- Host nodes -->
  <circle cx="150" cy="350" r="22" fill="#11111b" stroke="#A1A1AA" stroke-width="1.5"/>
  <text x="150" y="354" fill="#A1A1AA" font-family="'Fira Code', monospace" font-size="9" text-anchor="middle">VLAN10</text>

  <circle cx="300" cy="350" r="22" fill="#11111b" stroke="#10B981" stroke-width="1.5"/>
  <text x="300" y="354" fill="#10B981" font-family="'Fira Code', monospace" font-size="9" text-anchor="middle">SERVER</text>

  <circle cx="500" cy="350" r="22" fill="#11111b" stroke="#EC4899" stroke-width="1.5"/>
  <text x="500" y="354" fill="#EC4899" font-family="'Fira Code', monospace" font-size="9" text-anchor="middle">FIREWALL</text>

  <circle cx="650" cy="350" r="22" fill="#11111b" stroke="#A1A1AA" stroke-width="1.5"/>
  <text x="650" y="354" fill="#A1A1AA" font-family="'Fira Code', monospace" font-size="9" text-anchor="middle">VLAN20</text>

  <text x="400" y="415" fill="#A1A1AA" font-family="'Inter', sans-serif" font-size="13" letter-spacing="1.5" text-anchor="middle">PACKET FLOW &amp; OSI PROTOCOL ARCHITECTURE</text>
</svg>''',

    "thumb_ethical.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="800" height="450">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0a0515"/>
      <stop offset="100%" stop-color="#140c24"/>
    </linearGradient>
  </defs>
  <rect width="800" height="450" fill="url(#bg)"/>

  <!-- Matrix rain subtle hint -->
  <g fill="#8B5CF6" opacity="0.12" font-family="'Fira Code', monospace" font-size="12">
    <text x="80" y="100">01100101 01110100 01101000</text>
    <text x="80" y="140">01101001 01100011 01100001</text>
    <text x="80" y="180">01101100 00100000 01101000</text>
    <text x="550" y="240">01100001 01100011 01101011</text>
    <text x="550" y="280">01101001 01101110 01100111</text>
  </g>

  <rect x="220" y="80" width="360" height="260" rx="14" fill="#11111B" stroke="#EC4899" stroke-width="2" stroke-opacity="0.5"/>
  <rect x="220" y="80" width="360" height="35" rx="14" fill="#1f142b"/>
  <rect x="220" y="105" width="360" height="10" fill="#1f142b"/>
  <circle cx="245" cy="97" r="5" fill="#EF4444"/>
  <circle cx="265" cy="97" r="5" fill="#F59E0B"/>
  <circle cx="285" cy="97" r="5" fill="#10B981"/>
  <text x="400" y="102" fill="#EC4899" font-family="'Fira Code', monospace" font-size="12" text-anchor="middle">kali-ethical-audit</text>

  <text x="250" y="150" fill="#EC4899" font-family="'Fira Code', monospace" font-size="13"># nmap -sV -sC -p- 10.10.11.x</text>
  <text x="250" y="180" fill="#06B6D4" font-family="'Fira Code', monospace" font-size="12">[+] Target identified: Authorized Lab VM</text>
  <text x="250" y="205" fill="#10B981" font-family="'Fira Code', monospace" font-size="12">[+] Web Service: Port 80 / HTTP</text>
  <text x="250" y="230" fill="#F59E0B" font-family="'Fira Code', monospace" font-size="12">[!] Flag: OWASP Top 10 Practice</text>
  <text x="250" y="260" fill="#C4B5FD" font-family="'Fira Code', monospace" font-size="12">[✓] Mitigation report generated</text>

  <text x="400" y="385" fill="#A1A1AA" font-family="'Inter', sans-serif" font-size="13" letter-spacing="2" text-anchor="middle">ETHICAL HACKING &amp; LAB RESEARCH</text>
</svg>''',

    "thumb_web.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="800" height="450">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#08080f"/>
      <stop offset="100%" stop-color="#12182b"/>
    </linearGradient>
  </defs>
  <rect width="800" height="450" fill="url(#bg)"/>
  
  <!-- Browser window frame -->
  <rect x="120" y="60" width="560" height="320" rx="10" fill="#11111B" stroke="#06B6D4" stroke-width="1.5" stroke-opacity="0.4"/>
  <rect x="120" y="60" width="560" height="40" rx="10" fill="#1a1e2e"/>
  <rect x="120" y="90" width="560" height="10" fill="#1a1e2e"/>
  <circle cx="145" cy="80" r="5" fill="#EF4444"/>
  <circle cx="165" cy="80" r="5" fill="#F59E0B"/>
  <circle cx="185" cy="80" r="5" fill="#10B981"/>
  <rect x="220" y="70" width="360" height="20" rx="5" fill="#0d111c"/>
  <text x="240" y="84" fill="#A1A1AA" font-family="'Fira Code', monospace" font-size="11">https://shahilbk.dev/modern-web</text>

  <!-- Web content skeleton -->
  <rect x="150" y="125" width="220" height="24" rx="4" fill="#8B5CF6" opacity="0.8"/>
  <rect x="150" y="165" width="300" height="12" rx="3" fill="#3f3f5a"/>
  <rect x="150" y="185" width="260" height="12" rx="3" fill="#3f3f5a"/>
  
  <rect x="150" y="220" width="150" height="120" rx="8" fill="#191d2d" stroke="#8B5CF6" stroke-width="1"/>
  <rect x="320" y="220" width="150" height="120" rx="8" fill="#191d2d" stroke="#06B6D4" stroke-width="1"/>
  <rect x="490" y="220" width="150" height="120" rx="8" fill="#191d2d" stroke="#10B981" stroke-width="1"/>

  <text x="400" y="415" fill="#A1A1AA" font-family="'Inter', sans-serif" font-size="13" letter-spacing="1.5" text-anchor="middle">SECURE &amp; MODERN WEB ARCHITECTURE</text>
</svg>''',

    "thumb_tutorials.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="800" height="450">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0c0c17"/>
      <stop offset="100%" stop-color="#17172f"/>
    </linearGradient>
  </defs>
  <rect width="800" height="450" fill="url(#bg)"/>

  <!-- Stepper / Roadmap / Tutorial stages -->
  <g stroke="#8B5CF6" stroke-width="3">
    <line x1="200" y1="200" x2="600" y2="200"/>
  </g>

  <!-- Step 1 -->
  <circle cx="200" cy="200" r="30" fill="#11111B" stroke="#8B5CF6" stroke-width="3"/>
  <text x="200" y="206" fill="#8B5CF6" font-family="'Fira Code', monospace" font-size="14" font-weight="bold" text-anchor="middle">01</text>
  <text x="200" y="255" fill="#FFFFFF" font-family="'Inter', sans-serif" font-size="12" font-weight="600" text-anchor="middle">Plan &amp; Scope</text>

  <!-- Step 2 -->
  <circle cx="400" cy="200" r="30" fill="#11111B" stroke="#06B6D4" stroke-width="3"/>
  <text x="400" y="206" fill="#06B6D4" font-family="'Fira Code', monospace" font-size="14" font-weight="bold" text-anchor="middle">02</text>
  <text x="400" y="255" fill="#FFFFFF" font-family="'Inter', sans-serif" font-size="12" font-weight="600" text-anchor="middle">Build Solution</text>

  <!-- Step 3 -->
  <circle cx="600" cy="200" r="30" fill="#11111B" stroke="#10B981" stroke-width="3"/>
  <text x="600" y="206" fill="#10B981" font-family="'Fira Code', monospace" font-size="14" font-weight="bold" text-anchor="middle">03</text>
  <text x="600" y="255" fill="#FFFFFF" font-family="'Inter', sans-serif" font-size="12" font-weight="600" text-anchor="middle">Test &amp; Deploy</text>

  <text x="400" y="110" fill="#C4B5FD" font-family="'Fira Code', monospace" font-size="14" letter-spacing="1" text-anchor="middle">[STEP-BY-STEP PROJECT TUTORIALS]</text>
  <text x="400" y="380" fill="#A1A1AA" font-family="'Inter', sans-serif" font-size="13" letter-spacing="2" text-anchor="middle">HANDS-ON SOFTWARE &amp; SECURITY ENGINEERING</text>
</svg>''',

    "thumb_default.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="800" height="450">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#08080f"/>
      <stop offset="50%" stop-color="#141426"/>
      <stop offset="100%" stop-color="#08080f"/>
    </linearGradient>
    <linearGradient id="accent" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#8B5CF6"/>
      <stop offset="100%" stop-color="#06B6D4"/>
    </linearGradient>
  </defs>
  <rect width="800" height="450" fill="url(#bg)"/>
  <circle cx="400" cy="225" r="140" fill="#8B5CF6" opacity="0.08" filter="blur(50px)"/>
  
  <rect x="250" y="110" width="300" height="200" rx="12" fill="#11111B" stroke="url(#accent)" stroke-width="2"/>
  <path d="M330 160 L470 160 M330 190 L440 190 M330 220 L400 220 M330 250 L450 250" stroke="#8B5CF6" stroke-width="3" stroke-linecap="round" opacity="0.7"/>
  
  <text x="400" y="360" fill="#FFFFFF" font-family="'Inter', sans-serif" font-size="16" font-weight="700" letter-spacing="1" text-anchor="middle">SHAHIL B.K. &mdash; TECHNICAL ARTICLES</text>
  <text x="400" y="385" fill="#A1A1AA" font-family="'Fira Code', monospace" font-size="12" letter-spacing="1" text-anchor="middle">Python / Django / Cybersecurity / Networking</text>
</svg>'''
}

for name, content in svgs.items():
    file_path = os.path.join(SVG_DIR, name)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content.strip())
    print(f"Created {name}")
print("All blog thumbnail assets created successfully.")
