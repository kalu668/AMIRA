"""
Force reload all fixtures - clears existing data first
"""
from django.core.management.base import BaseCommand
from django.core.management import call_command


class Command(BaseCommand):
    help = 'Force reload all fixtures (clears existing data first)'

    def handle(self, *args, **options):
        from dashboard.models import LandingPageVideo
        from reviews.models import Review
        from store.models import Category, Product
        
        self.stdout.write('Force reloading fixtures...')
        
        # Clear and reload landing videos
        self.stdout.write('  Clearing landing videos...')
        LandingPageVideo.objects.all().delete()
        
        # Clear and reload reviews (only featured ones we control)
        self.stdout.write('  Clearing featured reviews...')
        Review.objects.filter(is_featured=True).delete()
        
        # Reload fixtures
        self.stdout.write('  Loading fixtures...')
        call_command('loaddata', 'fixtures/categories.json', verbosity=0)
        call_command('loaddata', 'fixtures/products.json', verbosity=0)
        call_command('loaddata', 'fixtures/landing_videos.json', verbosity=0)
        call_command('loaddata', 'fixtures/reviews.json', verbosity=0)
        
        # Report counts
        self.stdout.write(self.style.SUCCESS(f'  ✓ Categories: {Category.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(f'  ✓ Products: {Product.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(f'  ✓ Landing Videos: {LandingPageVideo.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(f'  ✓ Reviews: {Review.objects.filter(is_featured=True).count()}'))
        
        self.stdout.write(self.style.SUCCESS('Force reload complete!'))
