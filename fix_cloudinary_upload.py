"""
Re-upload media files to Cloudinary with correct paths matching database
"""
import os
import sys
import django
from pathlib import Path

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'amira_jewelers.settings')
django.setup()

import cloudinary
import cloudinary.uploader
from django.conf import settings

# Configure Cloudinary
cloudinary.config(
    cloud_name=settings.CLOUDINARY_STORAGE['CLOUD_NAME'],
    api_key=settings.CLOUDINARY_STORAGE['API_KEY'],
    api_secret=settings.CLOUDINARY_STORAGE['API_SECRET']
)

def upload_media():
    """Upload all media files with correct paths"""
    
    media_root = Path(settings.MEDIA_ROOT)
    print(f"📁 Media folder: {media_root}")
    
    # Supported extensions - IMAGES ONLY (skip large videos for now)
    image_ext = {'.jpg', '.jpeg', '.png', '.webp', '.gif'}
    video_ext = set()  # Skip videos - they're too large
    
    stats = {'uploaded': 0, 'skipped': 0, 'failed': 0}
    
    # Get all files first
    all_files = [f for f in media_root.rglob('*') if f.is_file() and f.suffix.lower() in image_ext]
    total = len(all_files)
    print(f"📦 Found {total} image files to upload\n")
    
    for idx, file_path in enumerate(all_files, 1):
        ext = file_path.suffix.lower()
        
        # Get relative path from media root (this matches DB values)
        relative_path = file_path.relative_to(media_root)
        
        # Public ID: media/<path_without_extension>
        # Django cloudinary_storage looks for: media/<path>
        public_id = f"media/{relative_path.with_suffix('')}".replace('\\', '/')
        
        resource_type = 'video' if ext in video_ext else 'image'
        
        try:
            result = cloudinary.uploader.upload(
                str(file_path),
                public_id=public_id,
                resource_type=resource_type,
                overwrite=True,
                invalidate=True
            )
            stats['uploaded'] += 1
            if stats['uploaded'] % 20 == 0:
                print(f"✅ Uploaded {stats['uploaded']}/{total}...")
            
        except Exception as e:
            if 'already exists' in str(e).lower():
                stats['skipped'] += 1
                print(f"⊘ {relative_path} (exists)")
            else:
                stats['failed'] += 1
                print(f"❌ {relative_path}: {e}")
    
    print(f"\n{'='*50}")
    print(f"✅ Uploaded: {stats['uploaded']}")
    print(f"⊘ Skipped: {stats['skipped']}")
    print(f"❌ Failed: {stats['failed']}")
    print(f"{'='*50}")

if __name__ == '__main__':
    print("🚀 Re-uploading media to Cloudinary with correct paths...")
    upload_media()
