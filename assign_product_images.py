import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'amira_jewelers.settings')
django.setup()

from store.models import Product
from django.core.files import File
from pathlib import Path

# Get all images from media/products
media_path = Path('media/products')
image_files = list(media_path.glob('*.jpg')) + list(media_path.glob('*.png'))

print(f"Found {len(image_files)} images in media/products")

if not image_files:
    print("No images found! Please check the media/products folder.")
    exit()

# Get all products without images
products_without_images = Product.objects.filter(image='')
print(f"Found {products_without_images.count()} products without images")

# Shuffle images for random assignment
random.shuffle(image_files)

updated_count = 0
for i, product in enumerate(products_without_images):
    # Assign primary image
    img_index = i % len(image_files)
    img_path = image_files[img_index]
    relative_path = f'products/{img_path.name}'
    product.image = relative_path
    
    # Assign additional images (up to 10 total)
    for j in range(2, 11):  # image_2 through image_10
        additional_img_index = (i + j) % len(image_files)
        additional_img_path = image_files[additional_img_index]
        additional_relative_path = f'products/{additional_img_path.name}'
        setattr(product, f'image_{j}', additional_relative_path)
    
    product.save()
    updated_count += 1
    
    if updated_count % 50 == 0:
        print(f"Updated {updated_count} products...")

print(f"\n✅ Successfully assigned images to {updated_count} products!")
print(f"Each product now has up to 10 images assigned.")

# Also ensure featured products have images
featured_count = Product.objects.filter(is_featured=True, image='').count()
if featured_count > 0:
    print(f"\n⚠️ Warning: {featured_count} featured products still need images")
