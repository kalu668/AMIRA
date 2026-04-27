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

# Load product data fixtures (if database is empty)
echo "Loading product data..."
python manage.py loaddata fixtures/categories.json || echo "Categories already loaded or fixture missing"
python manage.py loaddata fixtures/products.json || echo "Products already loaded or fixture missing"
python manage.py loaddata fixtures/landing_videos.json || echo "Landing videos already loaded or fixture missing"
python manage.py loaddata fixtures/reviews.json || echo "Reviews already loaded or fixture missing"

echo "Build completed successfully!"
