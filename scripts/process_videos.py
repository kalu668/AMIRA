# Process Jewelry Videos
# Quick script to copy videos from local folder to media

import os, shutil
from pathlib import Path

source = Path(r'C:\Users\micha\Videos\my gold images\video')
dest = Path(r'C:\Users\micha\Documents\AMIRA\media\videos')
dest.mkdir(parents=True, exist_ok=True)

videos = list(source.glob('*.mp4'))[:6]  # First 6 videos
print(f'Found {len(videos)} videos')

for i, video in enumerate(videos, 1):
    new_name = f'showcase_{i}.mp4'
    shutil.copy2(video, dest / new_name)
    print(f'Copied: {new_name}')

print(f'Done! Videos in: {dest}')
