#!/usr/bin/env python
"""
YouTube Video Upload Script for Amira Jewelers
Uploads product videos to YouTube and stores video IDs in database
"""

import os
import sys
import json
import pickle
from pathlib import Path

# Google API imports
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

# Scopes required for YouTube upload
SCOPES = ['https://www.googleapis.com/auth/youtube.upload']

# Paths
CLIENT_SECRET_FILE = os.path.expanduser('~/.copilot/secrets/youtube_client_secret.json')
TOKEN_FILE = os.path.expanduser('~/.copilot/secrets/youtube_token.pickle')
VIDEOS_DIR = Path('media/products/videos')


def get_authenticated_service():
    """Authenticate with YouTube API"""
    credentials = None
    
    # Load existing token
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, 'rb') as token:
            credentials = pickle.load(token)
    
    # Refresh or get new credentials
    if not credentials or not credentials.valid:
        if credentials and credentials.expired and credentials.refresh_token:
            credentials.refresh(Request())
        else:
            if not os.path.exists(CLIENT_SECRET_FILE):
                print(f"ERROR: Client secret file not found: {CLIENT_SECRET_FILE}")
                sys.exit(1)
            
            flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET_FILE, SCOPES)
            credentials = flow.run_local_server(port=8080)
        
        # Save credentials for next run
        with open(TOKEN_FILE, 'wb') as token:
            pickle.dump(credentials, token)
    
    return build('youtube', 'v3', credentials=credentials)


def upload_video(youtube, video_path, title, description, category='22', privacy='unlisted'):
    """
    Upload a video to YouTube
    
    Args:
        youtube: Authenticated YouTube service
        video_path: Path to video file
        title: Video title
        description: Video description
        category: YouTube category ID (22 = People & Blogs)
        privacy: 'public', 'unlisted', or 'private'
    
    Returns:
        Video ID if successful, None otherwise
    """
    body = {
        'snippet': {
            'title': title,
            'description': description,
            'categoryId': category,
            'tags': ['gold jewelry', 'amira jewelers', 'luxury', '24k gold', 'jewelry showcase']
        },
        'status': {
            'privacyStatus': privacy,
            'selfDeclaredMadeForKids': False
        }
    }
    
    media = MediaFileUpload(
        video_path,
        chunksize=1024*1024,  # 1MB chunks
        resumable=True,
        mimetype='video/*'
    )
    
    try:
        request = youtube.videos().insert(
            part='snippet,status',
            body=body,
            media_body=media
        )
        
        response = None
        while response is None:
            status, response = request.next_chunk()
            if status:
                print(f"  Uploaded {int(status.progress() * 100)}%")
        
        video_id = response['id']
        print(f"  ✓ Video uploaded: https://youtu.be/{video_id}")
        return video_id
    
    except Exception as e:
        print(f"  ✗ Error uploading: {e}")
        return None


def main():
    """Main upload workflow"""
    print("=" * 50)
    print("Amira Jewelers - YouTube Video Uploader")
    print("=" * 50)
    
    # Check for videos
    if not VIDEOS_DIR.exists():
        print(f"No videos directory found: {VIDEOS_DIR}")
        return
    
    videos = list(VIDEOS_DIR.glob('*.mp4')) + list(VIDEOS_DIR.glob('*.webm')) + list(VIDEOS_DIR.glob('*.mov'))
    print(f"Found {len(videos)} videos to upload")
    
    if not videos:
        print("No videos to upload.")
        return
    
    # Authenticate
    print("\nAuthenticating with YouTube...")
    youtube = get_authenticated_service()
    print("✓ Authenticated successfully!")
    
    # Load existing uploads
    results_file = 'youtube_videos.json'
    if os.path.exists(results_file):
        with open(results_file, 'r') as f:
            uploaded = json.load(f)
        print(f"Loaded {len(uploaded)} previously uploaded videos")
    else:
        uploaded = {}
    
    # Upload videos (limit to avoid quota issues)
    max_uploads = 10  # YouTube daily limit for unverified apps
    uploaded_count = 0
    
    for i, video_path in enumerate(videos, 1):
        video_name = video_path.name
        
        # Skip if already uploaded
        if video_name in uploaded:
            print(f"\n[{i}/{len(videos)}] Skipping (already uploaded): {video_name}")
            continue
            
        # Stop if we've hit the daily limit
        if uploaded_count >= max_uploads:
            print(f"\n⚠️  Reached daily upload limit ({max_uploads}). Stopping to avoid quota issues.")
            break
            
        print(f"\n[{i}/{len(videos)}] Uploading: {video_name}")
        uploaded_count += 1
        
        # Generate title from filename
        title = video_path.stem.replace('_', ' ').replace('-', ' ').title()
        title = f"Amira Jewelers - {title}"
        
        description = f"""
Stunning gold jewelry from Amira Jewelers.

Premium 24K, 22K, and 18K gold jewelry collection.
Handcrafted with precision and elegance.

🌟 Visit our store: https://amiragold.trade
📞 Contact us for custom orders

#GoldJewelry #AmiraJewelers #LuxuryJewelry #24KGold #DubaiGold
        """.strip()
        
        video_id = upload_video(youtube, str(video_path), title, description)
        if video_id:
            uploaded[video_path.name] = video_id
            # Save progress after each successful upload
            with open(results_file, 'w') as f:
                json.dump(uploaded, f, indent=2)
            print(f"  ✓ Progress saved: {len(uploaded)}/{len(videos)} videos uploaded")
    
    # Save results
    results_file = 'youtube_videos.json'
    with open(results_file, 'w') as f:
        json.dump(uploaded, f, indent=2)
    
    print(f"\n{'=' * 50}")
    print(f"Upload complete! {len(uploaded)}/{len(videos)} videos uploaded")
    print(f"Video IDs saved to: {results_file}")
    print("=" * 50)


if __name__ == '__main__':
    main()
