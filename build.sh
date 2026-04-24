#!/usr/bin/env bash
# Render Build Script for Amira Jewelers
set -o errexit  # Exit on error

echo "🚀 Starting Render deployment build..."

# Upgrade pip
echo "📦 Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt

# Collect static files (uses Cloudinary for storage)
echo "📁 Collecting static files..."
python manage.py collectstatic --no-input --clear

# Run database migrations
echo "🗄️  Running database migrations..."
python manage.py migrate --no-input

# Create superuser if needed (optional - only on first deploy)
# python manage.py shell -c "from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.filter(username='admin').exists() or User.objects.create_superuser('admin', 'admin@amirajewelers.com', 'changeme123')"

echo "✅ Build completed successfully!"
