"""
Import all 147 showcase videos from media/videos/ into LandingPageVideo database
"""
import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'amira_jewelers.settings')
django.setup()

from dashboard.models import LandingPageVideo
from pathlib import Path

# Video titles and descriptions mapping
VIDEO_INFO = {
    'showcase_1.mp4': ('Gold Ring Collection', 'Explore our stunning range of 22K and 24K gold rings'),
    'showcase_2.mp4': ('Necklace Collection', 'Beautiful gold necklaces for every occasion'),
    'showcase_3.mp4': ('Bracelet Collection', 'Elegant gold bracelets and bangles'),
    'showcase_4.mp4': ('Wedding Collection', 'Bridal jewelry for your special day'),
    'showcase_5.mp4': ('Earrings Collection', 'Gold earrings in classic and modern styles'),
    'showcase_6.mp4': ('Visit Our Store', 'Take a virtual tour of our Dubai showroom'),
    'showcase_7.mp4': ('Luxury Collection', 'Premium gold pieces from our exclusive collection'),
    'showcase_8.mp4': ('Craftsmanship', 'Watch our artisans create perfect gold jewelry'),
    'showcase_9.mp4': ('Gold Details', 'Close-up views of intricate gold work'),
    'showcase_10.mp4': ('Special Occasions', 'Perfect jewelry for weddings and celebrations'),
    'showcase_11.mp4': ('Traditional Designs', 'Classic Arabic & Middle Eastern gold jewelry heritage'),
    'showcase_12.mp4': ('Men\'s Gold Collection', 'Bold and sophisticated gold pieces designed for men'),
}

# Generic titles for remaining videos
GENERIC_TITLES = [
    '24K Pure Gold Showcase',
    '22K Gold Jewelry Display',
    'Gold Pendant Collection',
    'Vintage Gold Pieces',
    'Modern Gold Designs',
    'Gold Chain Collection',
    'Gold Anklets & Toe Rings',
    'Gold Accessories',
    'Custom Gold Jewelry',
    'Gold Investment Pieces',
    'Antique Gold Collection',
    'Gold Sets & Combos',
    'Minimalist Gold Jewelry',
    'Statement Gold Pieces',
    'Daily Wear Gold',
    'Party Wear Gold',
    'Gold for Kids',
    'Gold Gifts',
    'Certified Gold Products',
    'Gold Maintenance Tips',
]

def import_videos():
    """Import all videos from media/videos/ directory"""
    
    # Clear existing videos
    existing_count = LandingPageVideo.objects.count()
    if existing_count > 0:
        print(f"⚠️  Found {existing_count} existing videos. Deleting...")
        LandingPageVideo.objects.all().delete()
        print(f"✓ Deleted {existing_count} videos")
    
    # Get videos directory
    videos_dir = Path('media/videos')
    if not videos_dir.exists():
        print(f"❌ Error: {videos_dir} directory not found!")
        return
    
    # Get all MP4 files
    video_files = sorted(videos_dir.glob('showcase_*.mp4'))
    total_files = len(video_files)
    
    if total_files == 0:
        print("❌ No showcase_*.mp4 files found!")
        return
    
    print(f"\n📹 Found {total_files} video files")
    print("=" * 60)
    
    imported = 0
    errors = 0
    
    for idx, video_path in enumerate(video_files, start=1):
        try:
            filename = video_path.name
            
            # Get title and description
            if filename in VIDEO_INFO:
                title, description = VIDEO_INFO[filename]
            else:
                # Use generic titles cycling through the list
                title_idx = (idx - len(VIDEO_INFO) - 1) % len(GENERIC_TITLES)
                title = GENERIC_TITLES[title_idx]
                description = f'Showcase video {idx} featuring our premium gold jewelry collection'
            
            # Create video entry (videos are on local filesystem, so we use a placeholder YouTube URL)
            # The actual video file is at media/videos/showcase_X.mp4
            # For now, we'll use YouTube placeholder URLs that can be replaced later
            video_url = f'https://www.youtube.com/watch?v=placeholder_{idx}'
            
            # Create the video record
            video = LandingPageVideo.objects.create(
                title=title,
                description=description,
                video_url=video_url,
                order=idx,
                is_active=True
            )
            
            imported += 1
            
            if idx <= 12:
                print(f"✓ [{idx:3d}/{total_files}] {filename:25s} → {title}")
            elif idx == 13:
                print(f"  ... importing remaining {total_files - 12} videos ...")
            
        except Exception as e:
            errors += 1
            print(f"✗ [{idx:3d}/{total_files}] {filename:25s} → ERROR: {e}")
    
    print("=" * 60)
    print(f"\n📊 IMPORT SUMMARY:")
    print(f"   Total files found: {total_files}")
    print(f"   Successfully imported: {imported}")
    print(f"   Errors: {errors}")
    print(f"\n✅ Import complete!")
    
    # Display first 12 videos
    print("\n📋 First 12 Videos in Database:")
    for video in LandingPageVideo.objects.all()[:12]:
        print(f"   {video.order:2d}. {video.title}")
    
    if total_files > 12:
        print(f"   ... and {total_files - 12} more videos")

if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("  🎬 IMPORTING SHOWCASE VIDEOS TO DATABASE")
    print("=" * 60)
    import_videos()
    print()
