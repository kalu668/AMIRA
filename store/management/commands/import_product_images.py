"""
Import product images from static folder into ProductImage model.
Automatically links images to products and creates gallery views.

Usage:
    python manage.py import_product_images
"""

import os
from pathlib import Path
from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from store.models import Product, ProductImage, Category


class Command(BaseCommand):
    help = 'Import product images from static folder into database'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Run without actually saving to database',
        )
        parser.add_argument(
            '--category',
            type=str,
            help='Import images for specific category only',
        )

    def handle(self, *args, **options):
        dry_run = options.get('dry_run')
        category_filter = options.get('category')
        
        # Path to product images
        static_path = Path(__file__).resolve().parent.parent.parent.parent / 'static' / 'images' / 'products'
        
        self.stdout.write(self.style.SUCCESS('🖼️  PRODUCT IMAGE IMPORT SCRIPT'))
        self.stdout.write(f'Source: {static_path}\n')
        
        if not static_path.exists():
            self.stdout.write(self.style.ERROR(f'❌ Path not found: {static_path}'))
            return
        
        # Map category folders to product categories
        category_map = {
            'Rings': 'Rings',
            'Necklaces': 'Necklaces',
            'Bracelets': 'Bracelets',
            'Earrings': 'Earrings',
            'Pendants': 'Pendants',
            'Sets': 'Sets',
        }
        
        total_imported = 0
        
        for folder_name, category_name in category_map.items():
            # Filter if specific category requested
            if category_filter and folder_name.lower() != category_filter.lower():
                continue
            
            # Get or create category
            try:
                category = Category.objects.get(name=category_name)
            except Category.DoesNotExist:
                self.stdout.write(self.style.WARNING(f'⚠️  Category not found: {category_name}'))
                continue
            
            # Get products in this category
            products = list(category.products.all().order_by('name'))
            if not products:
                self.stdout.write(self.style.WARNING(f'⚠️  No products in category: {category_name}'))
                continue
            
            # Get images for this category
            category_path = static_path / folder_name
            if not category_path.exists():
                self.stdout.write(self.style.WARNING(f'⚠️  Category folder not found: {folder_name}'))
                continue
            
            image_files = sorted([
                f for f in category_path.iterdir()
                if f.suffix.lower() in ('.jpg', '.jpeg', '.png', '.webp')
            ])
            self.stdout.write(f'\n📁 {folder_name}: {len(image_files)} images for {len(products)} products')
            
            if not image_files:
                self.stdout.write(self.style.WARNING(f'   ⚠️  No JPG images found in {folder_name}'))
                continue
            
            # Distribute images across products
            images_per_product = len(image_files) // len(products)
            if images_per_product == 0:
                images_per_product = 1
            
            self.stdout.write(f'   📷 ~{images_per_product} images per product')
            
            product_idx = 0
            image_idx = 0
            
            for image_file in image_files:
                if product_idx >= len(products):
                    break
                
                product = products[product_idx]
                relative_path = f'products/{folder_name}/{image_file.name}'
                
                try:
                    # Check if image already exists
                    existing = ProductImage.objects.filter(
                        product=product,
                        image=relative_path
                    ).exists()
                    
                    if existing:
                        self.stdout.write(f'   ⏭️  Skipping (already imported): {image_file.name}')
                        image_idx += 1
                        if image_idx >= images_per_product and product_idx < len(products) - 1:
                            product_idx += 1
                            image_idx = 0
                        continue
                    
                    # Read image file
                    with open(image_file, 'rb') as f:
                        image_content = ContentFile(f.read(), name=image_file.name)
                    
                    # Determine variation type
                    if image_idx == 0:
                        variation_type = 'main'
                        is_primary = True
                    elif image_idx == 1:
                        variation_type = 'angle1'
                        is_primary = False
                    elif image_idx == 2:
                        variation_type = 'angle2'
                        is_primary = False
                    elif image_idx == 3:
                        variation_type = 'detail'
                        is_primary = False
                    else:
                        variation_type = 'lifestyle'
                        is_primary = False
                    
                    # Create ProductImage
                    if not dry_run:
                        product_image = ProductImage(
                            product=product,
                            variation_type=variation_type,
                            is_primary=is_primary,
                            alt_text=f'{product.name} - {variation_type}',
                            order=image_idx,
                        )
                        product_image.image.save(image_file.name, image_content, save=True)
                        self.stdout.write(
                            f'   ✅ {product.name}: {image_file.name} ({variation_type})'
                        )
                    else:
                        self.stdout.write(
                            f'   [DRY-RUN] Would import {image_file.name} to {product.name}'
                        )
                    
                    total_imported += 1
                    
                except Exception as e:
                    self.stdout.write(
                        self.style.ERROR(f'   ❌ Error importing {image_file.name}: {str(e)}')
                    )
                
                # Move to next product after enough images
                image_idx += 1
                if image_idx >= images_per_product and product_idx < len(products) - 1:
                    product_idx += 1
                    image_idx = 0
        
        # Summary
        self.stdout.write('\n' + '='*70)
        if dry_run:
            self.stdout.write(self.style.SUCCESS(f'✅ DRY-RUN COMPLETE: Would import {total_imported} images'))
        else:
            self.stdout.write(self.style.SUCCESS(f'✅ IMPORT COMPLETE: {total_imported} images imported'))
        
        # Show statistics
        total_product_images = ProductImage.objects.count()
        products_with_images = Product.objects.filter(gallery_images__isnull=False).distinct().count()
        self.stdout.write(f'   📊 Total product images in DB: {total_product_images}')
        self.stdout.write(f'   📊 Products with images: {products_with_images}/{Product.objects.count()}')
        self.stdout.write('='*70 + '\n')
