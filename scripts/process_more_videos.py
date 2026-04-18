"""
Import MORE jewelry videos from local folder
Process 20 additional videos for the showcase
"""
import os
import sys
import shutil
from pathlib import Path

def process_more_videos():
    """Process 20 more videos from local folder"""
    
    # Source folder
    source_folder = Path(r'C:\Users\micha\Videos\my gold images\video')
    
    # Destination folder
    dest_folder = Path(__file__).parent.parent / 'media' / 'videos'
    dest_folder.mkdir(parents=True, exist_ok=True)
    
    # Get all MP4 files
    video_files = list(source_folder.glob('*.mp4'))
    print(f"Found {len(video_files)} total videos")
    
    # Already processed 6, so start from video 7
    start_index = 7
    max_videos = 26  # Process 20 more (7-26)
    
    videos_copied = 0
    
    for idx, video_file in enumerate(video_files[6:26], start=start_index):
        try:
            # Create destination filename
            dest_filename = f"showcase_{idx}.mp4"
            dest_path = dest_folder / dest_filename
            
            # Skip if already exists
            if dest_path.exists():
                print(f"   Skipping {dest_filename} (already exists)")
                continue
            
            # Copy video
            print(f"   Copying {video_file.name} to {dest_filename}")
            shutil.copy2(video_file, dest_path)
            videos_copied += 1
            
        except Exception as e:
            print(f"Error with {video_file.name}: {e}")
    
    print(f"\nPROCESSING COMPLETE!")
    print(f"   New videos copied: {videos_copied}")
    print(f"   Total videos in showcase: {len(list(dest_folder.glob('showcase_*.mp4')))}")
    print(f"   Destination: {dest_folder}")
    
    # List all showcase videos
    print(f"\nAll showcase videos:")
    for video in sorted(dest_folder.glob('showcase_*.mp4')):
        size_mb = video.stat().st_size / (1024 * 1024)
        print(f"   - {video.name} ({size_mb:.2f} MB)")

if __name__ == '__main__':
    process_more_videos()
