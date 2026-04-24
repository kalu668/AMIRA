"""
Migrate all media files to Cloudinary
This script uploads all local media files to Cloudinary and keeps track of what was uploaded.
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

# Configure Cloudinary
cloudinary.config(
    cloud_name=settings.CLOUDINARY_STORAGE['CLOUD_NAME'],
    api_key=settings.CLOUDINARY_STORAGE['API_KEY'],
    api_secret=settings.CLOUDINARY_STORAGE['API_SECRET']
)

def upload_to_cloudinary():
    """Upload all media files to Cloudinary"""
    
    media_root = settings.MEDIA_ROOT
    print(f"📁 Scanning media folder: {media_root}")
    
    if not os.path.exists(media_root):
        print("❌ Media folder not found!")
        return
    
    # Track statistics
    stats = {
        'total': 0,
        'uploaded': 0,
        'skipped': 0,
        'failed': 0,
        'total_size_mb': 0
    }
    
    # Supported file extensions
    supported_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.mp4', '.mov', '.avi']
    
    # Walk through all files
    for root, dirs, files in os.walk(media_root):
        for file in files:
            file_path = Path(root) / file
            ext = file_path.suffix.lower()
            
            if ext not in supported_extensions:
                continue
            
            stats['total'] += 1
            file_size_mb = file_path.stat().st_size / (1024 * 1024)
            stats['total_size_mb'] += file_size_mb
            
            # Get relative path from media root
            relative_path = file_path.relative_to(media_root)
            
            # Create folder structure in Cloudinary
            folder_parts = list(relative_path.parent.parts)
            folder = '/'.join(folder_parts) if folder_parts else 'root'
            
            # Create public_id (without extension)
            public_id = f"amira/{folder}/{file_path.stem}"
            
            try:
                print(f"\n📤 Uploading [{stats['uploaded']+1}/{stats['total']}]: {relative_path}")
                print(f"   Size: {file_size_mb:.2f} MB")
                
                # Determine resource type
                resource_type = 'video' if ext in ['.mp4', '.mov', '.avi'] else 'image'
                
                # Upload to Cloudinary
                result = cloudinary.uploader.upload(
                    str(file_path),
                    public_id=public_id,
                    resource_type=resource_type,
                    folder='',  # We handle folder in public_id
                    overwrite=True,
                    unique_filename=False,
                    use_filename=True
                )
                
                stats['uploaded'] += 1
                print(f"   ✅ Uploaded: {result['secure_url'][:80]}...")
                
            except Exception as e:
                stats['failed'] += 1
                print(f"   ❌ Failed: {str(e)}")
    
    # Print summary
    print("\n" + "="*60)
    print("📊 MIGRATION SUMMARY")
    print("="*60)
    print(f"Total files scanned: {stats['total']}")
    print(f"Successfully uploaded: {stats['uploaded']}")
    print(f"Failed: {stats['failed']}")
    print(f"Total size: {stats['total_size_mb']:.2f} MB")
    print("="*60)
    
    if stats['uploaded'] > 0:
        print("\n✅ Migration complete!")
        print("\n📝 Next steps:")
        print("1. Update Django settings to use Cloudinary (already configured)")
        print("2. Test your site to ensure media loads correctly")
        print("3. Once confirmed, run: git rm -r --cached media/")
        print("4. Add 'media/' to .gitignore")
        print("5. Commit and push (will be much faster!)")
    else:
        print("\n⚠️ No files were uploaded. Check your configuration.")

if __name__ == '__main__':
    print("🚀 Starting Cloudinary Migration...")
    print(f"Cloud Name: {settings.CLOUDINARY_STORAGE['CLOUD_NAME']}")
    
    if not settings.CLOUDINARY_STORAGE['CLOUD_NAME']:
        print("❌ Cloudinary not configured! Check your .env file.")
        sys.exit(1)
    
    confirm = input("\n⚠️  This will upload ALL media files to Cloudinary. Continue? (yes/no): ")
    if confirm.lower() == 'yes':
        upload_to_cloudinary()
    else:
        print("❌ Migration cancelled.")
