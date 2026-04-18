"""
Copy showcase videos to the Django media folder.

Reads from static/videos/products/ by default (works after git clone).
Pass a custom source path as the first argument to override, e.g.:

    python scripts/process_videos.py "C:\\Users\\micha\\Videos\\my gold images\\video"
"""
import os
import sys
import shutil
from pathlib import Path

# Setup Django so we can read MEDIA_ROOT
sys.path.insert(0, str(Path(__file__).parent.parent))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'amira_jewelers.settings')
import django
django.setup()
from django.conf import settings

if len(sys.argv) > 1:
    source = Path(sys.argv[1])
else:
    source = Path(__file__).parent.parent / 'static' / 'videos' / 'products'

dest = Path(settings.MEDIA_ROOT) / 'videos'
dest.mkdir(parents=True, exist_ok=True)

videos = sorted(f for f in source.iterdir() if f.suffix.lower() == '.mp4')
print(f'Found {len(videos)} videos in {source}')

copied = 0
for i, video in enumerate(videos, 1):
    new_name = f'showcase_{i}.mp4'
    dest_path = dest / new_name
    if dest_path.exists():
        print(f'Skipping {new_name} (already exists)')
        continue
    shutil.copy2(video, dest_path)
    copied += 1
    print(f'Copied: {video.name} → {new_name}')

print(f'\nDone! {copied} video(s) copied to: {dest}')
