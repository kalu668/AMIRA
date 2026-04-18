#!/usr/bin/env python
"""
Bulk upload images and videos to AMIRA store products
Run: python bulk_media_upload.py
"""
import os
import sys
import django
from pathlib import Path
from django.conf import settings

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'amira_jewelers.settings')
django.setup()

from store.models import Product, ProductImage, Category
from dashboard.models import StoreVideo
from django.core.files.base import ContentFile

IMAGES_BASE = Path(r"C:\Users\micha\Pictures\STORE")
VIDEOS_BASE = Path(r"C:\Users\micha\Videos\my gold images\video")

CATEGORY_MAPPING = {
    'Bracelets': 'Bracelets',
    'Earrings': 'Earrings',
    'Necklaces': 'Necklaces',
    'Pendants': 'Pendants',
    'Rings': 'Rings',
    'Sets': 'Sets',
}

VARIATION_TYPES = ['main', 'angle1', 'angle2', 'detail', 'lifestyle']

def upload_images():
    """Upload images from STORE folder to products"""
    print("📸 Starting image upload...")
    
    for cat_name, cat_folder in CATEGORY_MAPPING.items():
        folder_path = IMAGES_BASE / cat_folder
        if not folder_path.exists():
            print(f"  ⚠️  Folder not found: {folder_path}")
            continue
        
        # Get or create category
        category, _ = Category.objects.get_or_create(
            name=cat_name,
            defaults={'slug': cat_name.lower()}
        )
        
        # Get image files
        images = sorted([f for f in folder_path.iterdir() if f.suffix.lower() in ['.jpg', '.jpeg', '.png', '.webp']])
        print(f"  Found {len(images)} images in {cat_name}")
        
        # Create products and upload images
        for idx, img_file in enumerate(images, 1):
            # Create product for each image or group them
            product_name = f"{cat_name} - {idx}"
            product, _ = Product.objects.get_or_create(
                name=product_name,
                category=category,
                defaults={
                    'slug': f"{cat_name.lower()}-{idx}",
                    'description': f"Beautiful {cat_name} product",
                    'karat': '24k',
                    'weight_grams': 5.0,
                    'price': 100.00,
                    'availability': 'in_stock',
                }
            )
            
            # Skip if image already added
            if ProductImage.objects.filter(product=product, image__contains=img_file.name).exists():
                continue
            
            # Upload image
            try:
                with open(img_file, 'rb') as f:
                    var_type = VARIATION_TYPES[idx % len(VARIATION_TYPES)]
                    ProductImage.objects.create(
                        product=product,
                        image=ContentFile(f.read(), name=img_file.name),
                        variation_type=var_type,
                        is_primary=(idx == 1),
                        alt_text=f"{cat_name} product {idx}",
                        order=idx
                    )
                print(f"    ✓ {img_file.name}")
            except Exception as e:
                print(f"    ✗ Error uploading {img_file.name}: {e}")
    
    print("✅ Image upload complete!")

def upload_videos():
    """Upload product videos to store"""
    print("\n🎥 Starting video upload...")
    
    video_files = sorted([f for f in VIDEOS_BASE.iterdir() if f.suffix.lower() == '.mp4'])
    print(f"  Found {len(video_files)} videos")
    
    for idx, vid_file in enumerate(video_files[:50], 1):  # Limit to first 50
        # Check if already added
        if StoreVideo.objects.filter(title__contains=vid_file.stem).exists():
            continue
        
        try:
            with open(vid_file, 'rb') as f:
                StoreVideo.objects.create(
                    title=f"Gold Product - {idx}",
                    description=f"Premium gold jewelry showcase video",
                    video_url=f"file://{vid_file}",  # Local file path
                    featured=(idx <= 5),
                    order=idx
                )
            print(f"    ✓ {vid_file.name}")
        except Exception as e:
            print(f"    ✗ Error uploading {vid_file.name}: {e}")
    
    print("✅ Video upload complete!")

if __name__ == '__main__':
    print("🚀 AMIRA Bulk Media Upload Script")
    print("=" * 50)
    
    try:
        upload_images()
        upload_videos()
        print("\n" + "=" * 50)
        print("✅ All media uploaded successfully!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
