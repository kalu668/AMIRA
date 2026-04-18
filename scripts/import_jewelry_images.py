"""
Import jewelry images from local folder to Django media and assign to products
"""
import os
import sys
import django
import shutil
import random
from pathlib import Path

# Setup Django
sys.path.append(str(Path(__file__).parent.parent))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'amira_jewelers.settings')
django.setup()

from store.models import Product

def import_images():
    """Import images from local folder and assign to products"""
    
    # Source folder
    source_folder = r'C:\Users\micha\Videos\my gold images\image'
    
    # Django media folder
    project_root = Path(__file__).parent.parent
    media_folder = project_root / 'media' / 'products'
    media_folder.mkdir(parents=True, exist_ok=True)
    
    # Get all image files
    image_files = list(Path(source_folder).glob('*.jpg')) + \
                  list(Path(source_folder).glob('*.jpeg')) + \
                  list(Path(source_folder).glob('*.png')) + \
                  list(Path(source_folder).glob('*.webp'))
    
    print(f"✅ Found {len(image_files)} images in source folder")
    
    # Get all products without images
    products_without_images = Product.objects.filter(image='')
    print(f"✅ Found {products_without_images.count()} products without images")
    
    # Get all products (to fill those with images too)
    all_products = list(Product.objects.all())
    random.shuffle(all_products)
    
    images_copied = 0
    products_updated = 0
    
    # Copy images and assign to products
    for idx, image_file in enumerate(image_files):
        try:
            # Create destination filename (numbered for clarity)
            dest_filename = f"jewelry_{idx+1:03d}{image_file.suffix}"
            dest_path = media_folder / dest_filename
            
            # Copy image
            shutil.copy2(image_file, dest_path)
            images_copied += 1
            
            # Assign to a product (cycle through products)
            if idx < len(all_products):
                product = all_products[idx]
                product.image = f'products/{dest_filename}'
                product.save()
                products_updated += 1
                
                if (idx + 1) % 10 == 0:
                    print(f"   Processed {idx + 1} images...")
            
        except Exception as e:
            print(f"❌ Error with {image_file.name}: {e}")
    
    print(f"\n🎉 IMPORT COMPLETE!")
    print(f"   📸 Images copied: {images_copied}")
    print(f"   💍 Products updated: {products_updated}")
    print(f"   📁 Destination: {media_folder}")
    
    # Show sample products with images
    print(f"\n✨ Sample products with images:")
    for product in Product.objects.exclude(image='')[:5]:
        print(f"   - {product.name}: {product.image}")

if __name__ == '__main__':
    import_images()
