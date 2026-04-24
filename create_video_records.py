import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'amira_jewelers.settings')
django.setup()

from dashboard.models import LandingPageVideo
from pathlib import Path

# Get all video files from media/products/videos
video_path = Path('media/products/videos')
video_files = list(video_path.glob('*.mp4'))

print(f"Found {len(video_files)} video files")

if not video_files:
    print("No video files found!")
    exit()

# Delete old placeholder videos
LandingPageVideo.objects.all().delete()
print("Deleted old placeholder videos")

# Create new video records for actual files
titles = [
    "24K Gold Ring Collection",
    "Elegant Gold Necklaces",
    "Diamond-Studded Gold Bracelets",
    "Wedding Gold Sets",
    "Rose Gold Jewelry",
    "White Gold Collection",
    "Gold Earrings Showcase",
    "Luxury Gold Watches",
    "Gold Chains & Pendants",
    "Traditional Gold Jewelry",
    "Modern Gold Designs",
    "Gold Bangles Collection",
]

created_count = 0
for i, video_file in enumerate(video_files[:12]):  # Limit to 12 for homepage
    title = titles[i] if i < len(titles) else f"Gold Jewelry Showcase {i+1}"
    relative_path = f'products/videos/{video_file.name}'
    
    video = LandingPageVideo.objects.create(
        title=title,
        description=f"Beautiful showcase of our {title.lower()}",
        video_url=relative_path,  # Store as relative path
        order=i,
        is_active=True
    )
    created_count += 1
    print(f"Created: {title}")

print(f"\n✅ Successfully created {created_count} video records!")
