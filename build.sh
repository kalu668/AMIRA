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

# Collect static files (uses Cloudinary for storage)
echo "Collecting static files..."
python manage.py collectstatic --no-input --clear

# Run database migrations
echo "Running database migrations..."
python manage.py migrate --no-input

# Sync media to Cloudinary (only uploads missing files)
echo "Syncing media to Cloudinary..."
python manage.py sync_cloudinary --skip-existing || echo "Cloudinary sync skipped (no local media on Render)"

echo "Build completed successfully!"
