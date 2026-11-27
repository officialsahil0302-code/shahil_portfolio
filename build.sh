#!/usr/bin/env bash
# ============================================================
# Render / Railway Build Script for Shahil B.K. Portfolio
# ============================================================
set -o errexit

echo "==> Upgrading pip..."
pip install --upgrade pip

echo "==> Installing Python dependencies from requirements.txt..."
pip install -r requirements.txt

echo "==> Collecting static assets..."
python manage.py collectstatic --no-input --clear

echo "==> Applying database migrations..."
python manage.py migrate --no-input

echo "==> Build process completed successfully!"
