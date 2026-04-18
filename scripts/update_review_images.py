"""
Update reviews with real customer images
"""
import os
import sys
import django
from pathlib import Path

# Setup Django
sys.path.append(str(Path(__file__).parent.parent))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'amira_jewelers.settings')
django.setup()

from reviews.models import Review

def update_review_images():
    """Add real customer images to reviews"""
    
    reviews = list(Review.objects.all())
    print(f"Found {len(reviews)} reviews")
    
    updated = 0
    for i, review in enumerate(reviews[:15], 1):
        review.customer_image = f'customers/customer_{i}.jpg'
        review.save()
        print(f"✅ {review.customer_name}: customer_{i}.jpg")
        updated += 1
    
    print(f"\n🎉 Updated {updated} reviews with real images!")

if __name__ == '__main__':
    update_review_images()
