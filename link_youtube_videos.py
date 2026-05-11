#!/usr/bin/env python
"""
Link YouTube Videos to Products
Maps uploaded YouTube videos to products in the database
"""
import os
import sys
import json
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'amira_jewelers.settings')
django.setup()

from store.models import Product
from pathlib import Path


def main():
    print("=" * 60)
    print("Linking YouTube Videos to Products")
    print("=" * 60)
    
    # Load YouTube videos mapping
    youtube_file = 'youtube_videos.json'
    if not os.path.exists(youtube_file):
        print(f"ERROR: {youtube_file} not found!")
        print("Please run upload_to_youtube.py first.")
        return
    
    with open(youtube_file, 'r') as f:
        youtube_videos = json.load(f)
    
    print(f"\n✓ Loaded {len(youtube_videos)} YouTube video mappings")
    
    # Check if Product model has youtube_video_id field
    if not hasattr(Product, 'youtube_video_id'):
        print("\n⚠️  Product model needs 'youtube_video_id' field")
        print("Adding migration instructions...")
        print("\nRun these commands:")
        print("  1. python manage.py makemigrations")
        print("  2. python manage.py migrate")
        print("\nThen run this script again.")
        return
    
    # Map videos to products by matching video filenames to product video files
    linked_count = 0
    unlinked_videos = []
    
    for video_filename, youtube_id in youtube_videos.items():
        # Try to find product with this video file
        video_path = f'products/videos/{video_filename}'
        products = Product.objects.filter(video__icontains=video_filename)
        
        if products.exists():
            for product in products:
                product.youtube_video_id = youtube_id
                product.save(update_fields=['youtube_video_id'])
                print(f"✓ Linked: {product.name[:50]:50} → {youtube_id}")
                linked_count += 1
        else:
            unlinked_videos.append(video_filename)
    
    print(f"\n{'=' * 60}")
    print(f"✓ Linked {linked_count} YouTube videos to products")
    
    if unlinked_videos:
        print(f"\n⚠️  {len(unlinked_videos)} videos not linked (no matching products)")
        print("   These videos might not have associated products yet.")
        if len(unlinked_videos) <= 10:
            for vid in unlinked_videos:
                print(f"   - {vid}")
    
    print("=" * 60)


if __name__ == '__main__':
    main()
