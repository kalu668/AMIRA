#!/usr/bin/env python
"""
Assign YouTube Videos to Products
Maps uploaded YouTube videos to random products for showcase
"""
import os
import sys
import json
import random
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'amira_jewelers.settings')
django.setup()

from store.models import Product


def main():
    print("=" * 60)
    print("Assigning YouTube Videos to Products")
    print("=" * 60)
    
    # Load YouTube videos mapping
    youtube_file = 'youtube_videos.json'
    if not os.path.exists(youtube_file):
        print(f"ERROR: {youtube_file} not found!")
        return
    
    with open(youtube_file, 'r') as f:
        youtube_videos = json.load(f)
    
    print(f"\n✓ Loaded {len(youtube_videos)} YouTube videos")
    
    # Get products without YouTube videos
    products_without_videos = list(Product.objects.filter(
        youtube_video_id__isnull=True
    ) | Product.objects.filter(youtube_video_id=''))
    
    print(f"✓ Found {len(products_without_videos)} products without videos")
    
    if len(products_without_videos) == 0:
        print("\n✓ All products already have videos!")
        return
    
    # Shuffle for random assignment
    random.shuffle(products_without_videos)
    
    # Assign videos to products
    assigned = 0
    for video_filename, youtube_id in youtube_videos.items():
        if assigned >= len(products_without_videos):
            break
            
        product = products_without_videos[assigned]
        product.youtube_video_id = youtube_id
        product.save(update_fields=['youtube_video_id'])
        
        print(f"✓ {product.name[:45]:45} → https://youtu.be/{youtube_id}")
        assigned += 1
    
    print(f"\n{'=' * 60}")
    print(f"✓ Successfully assigned {assigned} YouTube videos to products")
    print(f"  {len(youtube_videos) - assigned} videos remaining for future products")
    print("=" * 60)


if __name__ == '__main__':
    main()
