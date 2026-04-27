"""
Sync product images to Cloudinary.
Run locally or on Render: python manage.py sync_cloudinary
"""
import os
from pathlib import Path
from django.core.management.base import BaseCommand
from django.conf import settings
import cloudinary
import cloudinary.uploader
import cloudinary.api


class Command(BaseCommand):
    help = 'Sync product images to Cloudinary with correct paths'

    def add_arguments(self, parser):
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Show what would be uploaded without actually uploading',
        )
        parser.add_argument(
            '--skip-existing',
            action='store_true', 
            default=True,
            help='Skip files that already exist on Cloudinary',
        )

    def handle(self, *args, **options):
        # Configure Cloudinary
        cloudinary.config(
            cloud_name=settings.CLOUDINARY_STORAGE['CLOUD_NAME'],
            api_key=settings.CLOUDINARY_STORAGE['API_KEY'],
            api_secret=settings.CLOUDINARY_STORAGE['API_SECRET']
        )
        
        self.stdout.write(f"☁️  Cloud: {settings.CLOUDINARY_STORAGE['CLOUD_NAME']}")
        
        media_root = Path(settings.MEDIA_ROOT)
        if not media_root.exists():
            self.stdout.write(self.style.ERROR(f'Media folder not found: {media_root}'))
            return
        
        # Get existing Cloudinary resources
        existing = set()
        if options['skip_existing']:
            self.stdout.write('📋 Checking existing Cloudinary resources...')
            try:
                for prefix in ['media/products', 'media/categories', 'media/reviews']:
                    result = cloudinary.api.resources(
                        type='upload', 
                        prefix=prefix,
                        max_results=500
                    )
                    for r in result.get('resources', []):
                        existing.add(r['public_id'])
                self.stdout.write(f'   Found {len(existing)} existing resources')
            except Exception as e:
                self.stdout.write(self.style.WARNING(f'Could not check existing: {e}'))
        
        # Supported extensions
        image_ext = {'.jpg', '.jpeg', '.png', '.webp', '.gif'}
        
        # Find all images
        all_files = [f for f in media_root.rglob('*') 
                     if f.is_file() and f.suffix.lower() in image_ext]
        
        self.stdout.write(f'📦 Found {len(all_files)} images to process')
        
        stats = {'uploaded': 0, 'skipped': 0, 'failed': 0}
        
        for idx, file_path in enumerate(all_files, 1):
            relative_path = file_path.relative_to(media_root)
            public_id = f"media/{str(relative_path.with_suffix('')).replace(chr(92), '/')}"
            
            if public_id in existing:
                stats['skipped'] += 1
                continue
            
            if options['dry_run']:
                self.stdout.write(f'  [DRY] Would upload: {relative_path} -> {public_id}')
                stats['uploaded'] += 1
                continue
            
            try:
                result = cloudinary.uploader.upload(
                    str(file_path),
                    public_id=public_id,
                    resource_type='image',
                    overwrite=True,
                    invalidate=True
                )
                stats['uploaded'] += 1
                
                if stats['uploaded'] % 20 == 0:
                    self.stdout.write(f"✅ Uploaded {stats['uploaded']} images...")
                    
            except Exception as e:
                stats['failed'] += 1
                self.stdout.write(self.style.ERROR(f'❌ {relative_path}: {e}'))
        
        self.stdout.write('')
        self.stdout.write('=' * 50)
        self.stdout.write(self.style.SUCCESS(f"✅ Uploaded: {stats['uploaded']}"))
        self.stdout.write(f"⊘ Skipped: {stats['skipped']}")
        if stats['failed']:
            self.stdout.write(self.style.ERROR(f"❌ Failed: {stats['failed']}"))
        self.stdout.write('=' * 50)
