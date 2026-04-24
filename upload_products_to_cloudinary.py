"""
Upload all product images from media/products/ to Cloudinary
"""
import os
import sys
import django
from pathlib import Path

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'amira_jewelers.settings')
django.setup()

import cloudinary
import cloudinary.uploader
from django.conf import settings

def upload_product_images():
    """Upload all product images to Cloudinary"""
    
    # Configure Cloudinary
    cloudinary.config(
        cloud_name=settings.CLOUDINARY_STORAGE['CLOUD_NAME'],
        api_key=settings.CLOUDINARY_STORAGE['API_KEY'],
        api_secret=settings.CLOUDINARY_STORAGE['API_SECRET']
    )
    
    products_dir = Path('media/products')
    
    if not products_dir.exists():
        print("❌ media/products/ directory not found!")
        return
    
    # Get all image files
    image_extensions = ['.jpg', '.jpeg', '.png', '.webp', '.gif']
    image_files = []
    
    for ext in image_extensions:
        image_files.extend(products_dir.rglob(f'*{ext}'))
        image_files.extend(products_dir.rglob(f'*{ext.upper()}'))
    
    print(f"📦 Found {len(image_files)} product images to upload")
    print(f"☁️  Uploading to Cloudinary: {settings.CLOUDINARY_STORAGE['CLOUD_NAME']}\n")
    
    uploaded = 0
    skipped = 0
    errors = 0
    
    for img_path in image_files:
        # Create public_id preserving folder structure
        relative_path = img_path.relative_to('media')
        public_id = str(relative_path.with_suffix('')).replace('\\', '/')
        
        try:
            # Upload to Cloudinary
            result = cloudinary.uploader.upload(
                str(img_path),
                public_id=public_id,
                folder="",  # Already in public_id
                resource_type="image",
                overwrite=False,  # Don't re-upload if exists
                invalidate=True
            )
            
            uploaded += 1
            if uploaded % 10 == 0:
                print(f"✓ Uploaded {uploaded}/{len(image_files)} images...")
            
        except cloudinary.exceptions.Error as e:
            if 'already exists' in str(e):
                skipped += 1
            else:
                errors += 1
                print(f"✗ Error uploading {img_path.name}: {e}")
        except Exception as e:
            errors += 1
            print(f"✗ Error uploading {img_path.name}: {e}")
    
    print(f"\n{'='*60}")
    print(f"✅ Upload Complete!")
    print(f"{'='*60}")
    print(f"✓ Uploaded: {uploaded}")
    print(f"⊘ Skipped (already exists): {skipped}")
    print(f"✗ Errors: {errors}")
    print(f"Total: {len(image_files)}")
    print(f"\n🌐 Images now available at:")
    print(f"https://res.cloudinary.com/{settings.CLOUDINARY_STORAGE['CLOUD_NAME']}/image/upload/products/...")

if __name__ == '__main__':
    upload_product_images()
