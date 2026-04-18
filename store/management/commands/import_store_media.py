"""
Import all local store media in one command.

Images
------
Reads every image from static/images/products/<Category>/ (or --images-dir) and
creates ProductImage records linked to existing products in that category.
Already-imported images are skipped (idempotent).

Videos
------
Copies every .mp4 from static/videos/products/ (or --videos-dir) to
<MEDIA_ROOT>/videos/ renamed showcase_1.mp4, showcase_2.mp4, … (idempotent).

Usage examples
--------------
  # Use bundled static assets (default — works after git clone):
  python manage.py import_store_media

  # Use custom local folders (e.g. on the developer's Windows machine):
  python manage.py import_store_media \\
      --images-dir "C:\\Users\\micha\\Pictures\\STORE" \\
      --videos-dir "C:\\Users\\micha\\Videos\\my gold images\\video"

  # Dry-run to preview what would happen without touching the DB or filesystem:
  python manage.py import_store_media --dry-run

  # Images only or videos only:
  python manage.py import_store_media --skip-videos
  python manage.py import_store_media --skip-images
"""

import shutil
from pathlib import Path

from django.conf import settings
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand

from store.models import Category, Product, ProductImage

IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.webp'}
VIDEO_EXTENSIONS = {'.mp4'}

VARIATION_ORDER = ['main', 'angle1', 'angle2', 'angle3', 'detail', 'lifestyle']

CATEGORY_FOLDERS = ['Bracelets', 'Earrings', 'Necklaces', 'Pendants', 'Rings', 'Sets']


class Command(BaseCommand):
    help = 'Import product images and showcase videos from local folders into the store'

    # ------------------------------------------------------------------ #
    #  Argument parsing                                                    #
    # ------------------------------------------------------------------ #

    def add_arguments(self, parser):
        default_images = (
            Path(__file__).resolve().parents[4] / 'static' / 'images' / 'products'
        )
        default_videos = (
            Path(__file__).resolve().parents[4] / 'static' / 'videos' / 'products'
        )

        parser.add_argument(
            '--images-dir',
            default=str(default_images),
            help=(
                'Root folder containing per-category image sub-folders '
                '(Bracelets, Earrings, …). '
                f'Default: {default_images}'
            ),
        )
        parser.add_argument(
            '--videos-dir',
            default=str(default_videos),
            help=(
                'Folder containing .mp4 video files. '
                f'Default: {default_videos}'
            ),
        )
        parser.add_argument(
            '--skip-images',
            action='store_true',
            help='Skip image import step.',
        )
        parser.add_argument(
            '--skip-videos',
            action='store_true',
            help='Skip video import step.',
        )
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Preview actions without writing anything to disk or database.',
        )

    # ------------------------------------------------------------------ #
    #  Entry point                                                         #
    # ------------------------------------------------------------------ #

    def handle(self, *args, **options):
        dry_run = options['dry_run']
        images_dir = Path(options['images_dir'])
        videos_dir = Path(options['videos_dir'])

        if dry_run:
            self.stdout.write(self.style.WARNING('⚠️  DRY-RUN mode — nothing will be saved.\n'))

        if not options['skip_images']:
            self._import_images(images_dir, dry_run)

        if not options['skip_videos']:
            self._import_videos(videos_dir, dry_run)

        self.stdout.write(self.style.SUCCESS('\n✅ import_store_media finished.\n'))

    # ------------------------------------------------------------------ #
    #  Image import                                                        #
    # ------------------------------------------------------------------ #

    def _import_images(self, images_dir: Path, dry_run: bool):
        self.stdout.write('\n📸 IMPORTING PRODUCT IMAGES')
        self.stdout.write(f'   Source: {images_dir}\n')

        if not images_dir.exists():
            self.stdout.write(
                self.style.ERROR(f'   ❌ Images directory not found: {images_dir}')
            )
            return

        total_imported = 0
        total_skipped = 0

        for folder_name in CATEGORY_FOLDERS:
            category_path = images_dir / folder_name
            if not category_path.exists():
                self.stdout.write(
                    self.style.WARNING(f'   ⚠️  Folder not found: {category_path}')
                )
                continue

            # Resolve category
            try:
                category = Category.objects.get(name__iexact=folder_name)
            except Category.DoesNotExist:
                self.stdout.write(
                    self.style.WARNING(
                        f'   ⚠️  Category "{folder_name}" not in DB — run seed_products first'
                    )
                )
                continue

            products = list(category.products.filter(is_active=True).order_by('name'))
            if not products:
                self.stdout.write(
                    self.style.WARNING(
                        f'   ⚠️  No products in "{folder_name}" — run seed_products first'
                    )
                )
                continue

            image_files = sorted(
                f for f in category_path.iterdir()
                if f.is_file() and f.suffix.lower() in IMAGE_EXTENSIONS
            )

            self.stdout.write(
                f'   📁 {folder_name}: {len(image_files)} images → {len(products)} products'
            )

            if not image_files:
                continue

            images_per_product = max(1, len(image_files) // len(products))
            product_idx = 0
            image_idx = 0

            for image_file in image_files:
                if product_idx >= len(products):
                    break

                product = products[product_idx]

                # Skip already-imported image (match by filename suffix)
                if ProductImage.objects.filter(
                    product=product, image__endswith=image_file.name
                ).exists():
                    total_skipped += 1
                    image_idx += 1
                    if image_idx >= images_per_product and product_idx < len(products) - 1:
                        product_idx += 1
                        image_idx = 0
                    continue

                variation_type = VARIATION_ORDER[min(image_idx, len(VARIATION_ORDER) - 1)]
                is_primary = image_idx == 0

                if not dry_run:
                    try:
                        with open(image_file, 'rb') as fh:
                            content = ContentFile(fh.read(), name=image_file.name)
                        pi = ProductImage(
                            product=product,
                            variation_type=variation_type,
                            is_primary=is_primary,
                            alt_text=f'{product.name} — {variation_type}',
                            order=image_idx,
                        )
                        pi.image.save(image_file.name, content, save=True)
                        total_imported += 1
                        self.stdout.write(
                            f'      ✅ [{folder_name}] {product.name} ← {image_file.name}'
                        )
                    except Exception as exc:
                        self.stdout.write(
                            self.style.ERROR(
                                f'      ❌ {image_file.name}: {exc}'
                            )
                        )
                else:
                    self.stdout.write(
                        f'      [DRY-RUN] {product.name} ← {image_file.name} ({variation_type})'
                    )
                    total_imported += 1

                image_idx += 1
                if image_idx >= images_per_product and product_idx < len(products) - 1:
                    product_idx += 1
                    image_idx = 0

        self.stdout.write(
            self.style.SUCCESS(
                f'\n   📊 Imported: {total_imported}  |  Skipped (already exist): {total_skipped}'
            )
        )
        if not dry_run:
            from store.models import Product as P
            pi_count = ProductImage.objects.count()
            p_with = P.objects.filter(gallery_images__isnull=False).distinct().count()
            self.stdout.write(
                f'   📊 Total ProductImage records: {pi_count}'
                f'  |  Products with images: {p_with}/{P.objects.count()}'
            )

    # ------------------------------------------------------------------ #
    #  Video import                                                        #
    # ------------------------------------------------------------------ #

    def _import_videos(self, videos_dir: Path, dry_run: bool):
        self.stdout.write('\n🎬 IMPORTING SHOWCASE VIDEOS')
        self.stdout.write(f'   Source: {videos_dir}\n')

        if not videos_dir.exists():
            self.stdout.write(
                self.style.ERROR(f'   ❌ Videos directory not found: {videos_dir}')
            )
            return

        video_files = sorted(
            f for f in videos_dir.iterdir()
            if f.is_file() and f.suffix.lower() in VIDEO_EXTENSIONS
        )

        if not video_files:
            self.stdout.write(self.style.WARNING('   ⚠️  No .mp4 files found.'))
            return

        dest_dir = Path(settings.MEDIA_ROOT) / 'videos'
        self.stdout.write(f'   Destination: {dest_dir}\n')

        if not dry_run:
            dest_dir.mkdir(parents=True, exist_ok=True)

        copied = 0
        skipped = 0

        for idx, video_file in enumerate(video_files, start=1):
            dest_name = f'showcase_{idx}.mp4'
            dest_path = dest_dir / dest_name

            if dest_path.exists():
                self.stdout.write(f'   ⏭️  Skipping {dest_name} (already exists)')
                skipped += 1
                continue

            if not dry_run:
                try:
                    shutil.copy2(video_file, dest_path)
                    self.stdout.write(f'   ✅ {video_file.name} → {dest_name}')
                    copied += 1
                except Exception as exc:
                    self.stdout.write(
                        self.style.ERROR(f'   ❌ {video_file.name}: {exc}')
                    )
            else:
                self.stdout.write(
                    f'   [DRY-RUN] {video_file.name} → {dest_name}'
                )
                copied += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'\n   📊 Copied: {copied}  |  Skipped (already exist): {skipped}'
            )
        )
        if not dry_run and copied:
            self.stdout.write(
                '   💡 Videos are now available at '
                f'{settings.MEDIA_URL}videos/showcase_1.mp4 … showcase_{copied + skipped}.mp4'
            )
