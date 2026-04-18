"""
Import jewelry images from local folder to Django media and assign to products.

By default reads from the bundled static/images/products/ folder so it works
after a normal git clone.  Pass the path to your local STORE folder as the
first argument to override:

    python scripts/import_jewelry_images.py "C:\\Users\\micha\\Pictures\\STORE"
"""
import os
import sys
import shutil
import random
from pathlib import Path

# Setup Django
sys.path.insert(0, str(Path(__file__).parent.parent))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'amira_jewelers.settings')

import django
django.setup()

from django.conf import settings
from store.models import Product

CATEGORY_FOLDERS = ['Bracelets', 'Earrings', 'Necklaces', 'Pendants', 'Rings', 'Sets']
IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.webp'}


def import_images(source_folder: Path):
    """Copy images from source_folder and assign to products."""
    media_folder = Path(settings.MEDIA_ROOT) / 'products'
    media_folder.mkdir(parents=True, exist_ok=True)

    # Collect all images (from category sub-folders if they exist, otherwise flat)
    image_files: list[Path] = []
    for cat in CATEGORY_FOLDERS:
        cat_path = source_folder / cat
        if cat_path.exists():
            image_files += [
                f for f in cat_path.iterdir()
                if f.is_file() and f.suffix.lower() in IMAGE_EXTENSIONS
            ]
    if not image_files:
        # Flat folder (no sub-folders)
        image_files = [
            f for f in source_folder.iterdir()
            if f.is_file() and f.suffix.lower() in IMAGE_EXTENSIONS
        ]

    print(f"Found {len(image_files)} images in {source_folder}")

    all_products = list(Product.objects.all())
    random.shuffle(all_products)
    print(f"Found {len(all_products)} products")

    images_copied = 0
    products_updated = 0

    for idx, image_file in enumerate(image_files):
        try:
            dest_filename = f"jewelry_{idx + 1:03d}{image_file.suffix}"
            dest_path = media_folder / dest_filename

            if not dest_path.exists():
                shutil.copy2(image_file, dest_path)
                images_copied += 1

            if idx < len(all_products):
                product = all_products[idx]
                product.image = f'products/{dest_filename}'
                product.save(update_fields=['image'])
                products_updated += 1

            if (idx + 1) % 20 == 0:
                print(f"   Processed {idx + 1} images…")

        except Exception as exc:
            print(f"Error with {image_file.name}: {exc}")

    print(f"\n🎉 IMPORT COMPLETE!")
    print(f"   📸 Images copied: {images_copied}")
    print(f"   💍 Products updated: {products_updated}")
    print(f"   📁 Destination: {media_folder}")

    print("\n✨ Sample products with images:")
    for product in Product.objects.exclude(image='')[:5]:
        print(f"   - {product.name}: {product.image}")


if __name__ == '__main__':
    if len(sys.argv) > 1:
        src = Path(sys.argv[1])
    else:
        # Default: use bundled static folder
        src = Path(__file__).parent.parent / 'static' / 'images' / 'products'

    if not src.exists():
        print(f"❌ Folder not found: {src}")
        sys.exit(1)

    import_images(src)
