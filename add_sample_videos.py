"""
Add sample YouTube videos to LandingPageVideo for testing.
Run this once to populate the database with sample jewelry videos.

Usage: python add_sample_videos.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'amira_jewelers.settings')
django.setup()

from dashboard.models import LandingPageVideo

# Sample gold jewelry YouTube videos (replace with your own)
SAMPLE_VIDEOS = [
    {
        'title': '24K Gold Ring Collection',
        'description': 'Explore our stunning range of 22K and 24K gold rings',
        'video_url': 'https://www.youtube.com/watch?v=dQw4w9WgXcQ',  # Replace with actual jewelry video
    },
    {
        'title': 'Gold Necklace Showcase',
        'description': 'Beautiful gold necklaces for every occasion',
        'video_url': 'https://www.youtube.com/watch?v=dQw4w9WgXcQ',  # Replace with actual jewelry video
    },
    {
        'title': 'Elegant Gold Bracelets',
        'description': 'Handcrafted gold bracelets and bangles',
        'video_url': 'https://www.youtube.com/watch?v=dQw4w9WgXcQ',  # Replace with actual jewelry video
    },
]

def add_sample_videos():
    """Add sample videos to database"""
    
    existing = LandingPageVideo.objects.count()
    print(f"📹 Current videos in database: {existing}")
    
    if existing > 0:
        response = input("Videos already exist. Clear and replace? (y/N): ")
        if response.lower() == 'y':
            LandingPageVideo.objects.all().delete()
            print("✓ Cleared existing videos")
        else:
            print("Keeping existing videos. Exiting.")
            return
    
    print("\n📹 Adding sample videos...")
    print("=" * 50)
    
    for idx, video_data in enumerate(SAMPLE_VIDEOS, start=1):
        video = LandingPageVideo.objects.create(
            title=video_data['title'],
            description=video_data['description'],
            video_url=video_data['video_url'],
            order=idx,
            is_active=True
        )
        print(f"✓ Added: {video.title}")
    
    print("=" * 50)
    print(f"\n✅ Added {len(SAMPLE_VIDEOS)} sample videos!")
    print("\n📝 Next steps:")
    print("   1. Go to Django Admin → Landing Page Videos")
    print("   2. Replace sample YouTube URLs with your actual jewelry video URLs")
    print("   3. Add more videos as needed")

if __name__ == '__main__':
    print("\n" + "=" * 50)
    print("  🎬 ADD SAMPLE YOUTUBE VIDEOS")
    print("=" * 50 + "\n")
    add_sample_videos()
    print()
