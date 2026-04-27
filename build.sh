#!/usr/bin/env bash
# Render Build Script for Amira Jewelers
set -o errexit  # Exit on error

echo "Starting Render deployment build..."

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Collect static files (images served from static/products/)
echo "Collecting static files..."
python manage.py collectstatic --no-input --clear

# Run database migrations
echo "Running database migrations..."
python manage.py migrate --no-input

# Load product data fixtures
echo "Loading product data..."
python manage.py force_reload_fixtures || {
    echo "Force reload failed, falling back to standard loaddata..."
    python manage.py loaddata fixtures/categories.json || echo "Categories failed"
    python manage.py loaddata fixtures/products.json || echo "Products failed"
    python manage.py loaddata fixtures/landing_videos.json || echo "Landing videos failed"
    python manage.py loaddata fixtures/reviews.json || echo "Reviews failed"
}

echo "Build completed successfully!"
