# PRODUCTION DEPLOYMENT GUIDE — SHAHIL B.K. PORTFOLIO

This guide provides end-to-end instructions for deploying the Django portfolio to production across multiple platforms (**Render**, **Railway**, or a **Linux VPS**).

---

## 1. Environment Variables Reference

Configure these environment variables in your hosting dashboard or production `.env`:

| Variable | Description | Example / Recommended Value |
| :--- | :--- | :--- |
| `SECRET_KEY` | Cryptographic secret key | `django-insecure-strong-random-50-character-key` |
| `DJANGO_DEBUG` | Production debug mode | `False` |
| `ALLOWED_HOSTS` | Authorized hostnames | `shahilbk.com,www.shahilbk.com,.onrender.com` |
| `CSRF_TRUSTED_ORIGINS` | Permitted origins for POST | `https://shahilbk.com,https://*.onrender.com` |
| `DATABASE_URL` | PostgreSQL connection URL | `postgresql://user:password@host:5432/dbname` |
| `SITE_URL` | Production website base URL | `https://shahilbk.com` |
| `EMAIL_BACKEND` | Django email backend | `django.core.mail.backends.smtp.EmailBackend` |
| `EMAIL_HOST` | SMTP server host | `smtp.gmail.com` |
| `EMAIL_PORT` | SMTP port | `587` |
| `EMAIL_USE_TLS` | Transport Layer Security | `True` |
| `EMAIL_HOST_USER` | SMTP username | `officialsahil0302@gmail.com` |
| `EMAIL_HOST_PASSWORD` | App-specific password | `your-16-char-app-password` |
| `NOTIFICATION_EMAIL` | Inbound notification recipient | `officialsahil0302@gmail.com` |

---

## 2. Option A: Deploying on Render (Recommended Free/Easy Platform)

Render natively supports Python applications and PostgreSQL databases.

### Method 1: Using the Blueprint (`render.yaml`)
1. Push your project to your GitHub repository:
   ```bash
   git init
   git add .
   git commit -m "Production release"
   git remote add origin https://github.com/officialsahil0302-code/shahil_portfolio.git
   git push -u origin main
   ```
2. Log into [Render Dashboard](https://dashboard.render.com/).
3. Click **New +** > **Blueprint**.
4. Connect your `shahil_portfolio` repository.
5. Render will automatically detect [`render.yaml`](render.yaml), provision:
   - A managed PostgreSQL database (`shahil-portfolio-db`).
   - A Python Web Service (`shahil-portfolio`).
   - Run `build.sh` automatically (`pip install`, `collectstatic`, `migrate`).
6. Click **Apply**.

### Method 2: Manual Web Service Setup on Render
1. Click **New +** > **Web Service**.
2. Select your repository.
3. Configure:
   - **Environment:** `Python 3`
   - **Region:** `Singapore (Southeast Asia)` or `Frankfurt`
   - **Branch:** `main`
   - **Build Command:** `./build.sh`
   - **Start Command:** `gunicorn portfolio.wsgi:application --bind 0.0.0.0:$PORT --workers 3`
4. Under **Environment Variables**, add:
   - `DJANGO_DEBUG` = `False`
   - `SECRET_KEY` = *(generate a secure string)*
   - `DATABASE_URL` = *(Internal Connection String of your Render PostgreSQL)*
   - `ALLOWED_HOSTS` = `.onrender.com,yourcustomdomain.com`
   - `CSRF_TRUSTED_ORIGINS` = `https://*.onrender.com,https://yourcustomdomain.com`
5. Click **Create Web Service**.

---

## 3. Option B: Deploying on Railway

1. Install Railway CLI or connect via web dashboard:
   ```bash
   npm i -g @railway/cli
   railway login
   railway init
   ```
2. In Railway Dashboard, create a project and add a **PostgreSQL** database plugin.
3. Connect your GitHub repository.
4. Railway automatically detects [`railway.json`](railway.json) and [`Procfile`](Procfile).
5. In **Variables**, link `DATABASE_URL`: `${{Postgres.DATABASE_URL}}`.
6. Add `DJANGO_DEBUG=False`, `SECRET_KEY`, and `ALLOWED_HOSTS=.up.railway.app,*`.
7. Railway will build and deploy automatically.

---

## 4. Option C: Deploying on Linux VPS (Ubuntu 22.04 / 24.04)

### Step 1: System Packages & PostgreSQL Setup
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y python3-pip python3-venv nginx postgresql postgresql-contrib libpq-dev

# Setup PostgreSQL database and user
sudo -u postgres psql
CREATE DATABASE shahildb;
CREATE USER shahil WITH PASSWORD 'YourStrongPasswordHere';
ALTER ROLE shahil SET client_encoding TO 'utf8';
ALTER ROLE shahil SET default_transaction_isolation TO 'read committed';
ALTER ROLE shahil SET timezone TO 'Asia/Kathmandu';
GRANT ALL PRIVILEGES ON DATABASE shahildb TO shahil;
\q
```

### Step 2: Clone Code & Configure Virtualenv
```bash
cd /var/www
sudo git clone https://github.com/officialsahil0302-code/shahil_portfolio.git
cd shahil_portfolio
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Create production .env file
cp .env.example .env
nano .env  # Edit database URL, SECRET_KEY, DEBUG=False

python manage.py migrate
python manage.py collectstatic --no-input
```

### Step 3: Configure Gunicorn Systemd Service
Create `/etc/systemd/system/gunicorn.service`:
```ini
[Unit]
Description=Gunicorn daemon for Shahil Portfolio
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/shahil_portfolio
ExecStart=/var/www/shahil_portfolio/venv/bin/gunicorn \
          --workers 3 \
          --bind unix:/run/gunicorn.sock \
          portfolio.wsgi:application

[Install]
WantedBy=multi-user.target
```
Enable and start the service:
```bash
sudo systemctl daemon-reload
sudo systemctl start gunicorn
sudo systemctl enable gunicorn
```

### Step 4: Configure Nginx Reverse Proxy
Create `/etc/nginx/sites-available/shahil_portfolio`:
```nginx
server {
    server_name shahilbk.com www.shahilbk.com;

    location = /favicon.ico { access_log off; log_not_found off; }

    location /static/ {
        alias /var/www/shahil_portfolio/staticfiles/;
        expires 30d;
        add_header Cache-Control "public, max-age=2592000";
    }

    location /media/ {
        alias /var/www/shahil_portfolio/media/;
        expires 7d;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/run/gunicorn.sock;
    }
}
```
Enable site and test Nginx:
```bash
sudo ln -s /etc/nginx/sites-available/shahil_portfolio /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### Step 5: Install Free SSL Certificate with Let's Encrypt
```bash
sudo apt install -y certbot python3-certbot-nginx
sudo certbot --nginx -d shahilbk.com -d www.shahilbk.com
```

---

## 5. Post-Deployment Database & Admin Setup

Once the web application is running:

1. **Create Administrator Superuser**:
   - On Render / Railway: Open the web service's **Shell** tab and run:
     ```bash
     python manage.py createsuperuser
     ```
   - On VPS:
     ```bash
     source venv/bin/activate
     python manage.py createsuperuser
     ```

2. **Access Django Administration**:
   - Navigate to `https://your-domain.com/admin/`.
   - Log in to manage projects, upload active resumes, review contact submissions, and author blog articles.
