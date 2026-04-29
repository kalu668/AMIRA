"""
TikTok Video URL Extractor
Extracts all video URLs from a TikTok profile
"""
import yt_dlp
import json

def get_tiktok_videos(username):
    """Get all video URLs from a TikTok profile"""
    tiktok_url = f'https://www.tiktok.com/@{username}'
    
    ydl_opts = {
        'quiet': True,
        'extract_flat': True,
        'ignoreerrors': True,
    }
    
    videos = []
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            result = ydl.extract_info(tiktok_url, download=False)
            
        if result and 'entries' in result:
            for video in result['entries']:
                if video:
                    video_id = video.get('id', '')
                    url = video.get('url') or video.get('webpage_url') or f"https://www.tiktok.com/@{username}/video/{video_id}"
                    title = video.get('title', 'No title')
                    videos.append({
                        'id': video_id,
                        'url': url,
                        'title': title
                    })
    except Exception as e:
        print(f"Error: {e}")
    
    return videos

if __name__ == "__main__":
    username = "amira_aldahab"
    print(f"Fetching videos from @{username}...\n")
    
    videos = get_tiktok_videos(username)
    
    if videos:
        print(f"Found {len(videos)} videos:\n")
        print("=" * 60)
        for i, video in enumerate(videos[:20], 1):
            print(f"{i}. {video['url']}")
        print("=" * 60)
        
        # Save to file
        with open('tiktok_videos.txt', 'w') as f:
            for video in videos:
                f.write(f"{video['url']}\n")
        print(f"\nSaved all URLs to tiktok_videos.txt")
    else:
        print("No videos found. The profile might be private or TikTok blocked the request.")
        print("\nAlternative: Manually copy video URLs from the TikTok app/website")
