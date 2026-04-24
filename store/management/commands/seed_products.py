from django.core.management.base import BaseCommand
from store.models import Category, Product
from decimal import Decimal


class Command(BaseCommand):
    help = 'Seed the database with sample gold jewelry products'

    def handle(self, *args, **options):
        self.stdout.write('Creating categories...')
        
        categories_data = [
            {'name': 'Rings', 'slug': 'rings', 'description': 'Elegant gold rings for every occasion', 'order': 1},
            {'name': 'Necklaces', 'slug': 'necklaces', 'description': 'Stunning gold necklaces and chains', 'order': 2},
            {'name': 'Bracelets', 'slug': 'bracelets', 'description': 'Beautiful gold bracelets and bangles', 'order': 3},
            {'name': 'Earrings', 'slug': 'earrings', 'description': 'Exquisite gold earrings', 'order': 4},
            {'name': 'Pendants', 'slug': 'pendants', 'description': 'Unique gold pendants and charms', 'order': 5},
            {'name': 'Sets', 'slug': 'sets', 'description': 'Complete gold jewelry sets', 'order': 6},
        ]
        
        categories = {}
        for cat_data in categories_data:
            cat, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults=cat_data
            )
            categories[cat_data['slug']] = cat
            status = 'Created' if created else 'Exists'
            self.stdout.write(f'  {status}: {cat.name}')
        
        self.stdout.write('\nCreating products...')
        
        products_data = [
            # Rings
            {'category': 'rings', 'name': 'Classic Gold Band Ring', 'karat': '22k', 'weight': 5.5, 'price': 850, 'featured': True},
            {'category': 'rings', 'name': 'Diamond Accent Engagement Ring', 'karat': '18k', 'weight': 4.2, 'price': 1200, 'discount': 1050, 'featured': True},
            {'category': 'rings', 'name': 'Twisted Rope Ring', 'karat': '22k', 'weight': 6.0, 'price': 920},
            {'category': 'rings', 'name': 'Vintage Filigree Ring', 'karat': '21k', 'weight': 4.8, 'price': 780},
            {'category': 'rings', 'name': 'Stackable Thin Band', 'karat': '18k', 'weight': 2.5, 'price': 380},
            
            # Necklaces
            {'category': 'necklaces', 'name': 'Cuban Link Chain 22"', 'karat': '22k', 'weight': 45.0, 'price': 6800, 'featured': True},
            {'category': 'necklaces', 'name': 'Rope Chain Necklace 20"', 'karat': '22k', 'weight': 25.0, 'price': 3800},
            {'category': 'necklaces', 'name': 'Figaro Chain 24"', 'karat': '21k', 'weight': 30.0, 'price': 4200, 'discount': 3900},
            {'category': 'necklaces', 'name': 'Box Chain Delicate 18"', 'karat': '18k', 'weight': 8.0, 'price': 1100},
            {'category': 'necklaces', 'name': 'Herringbone Choker', 'karat': '22k', 'weight': 15.0, 'price': 2300, 'featured': True},
            
            # Bracelets
            {'category': 'bracelets', 'name': 'Tennis Bracelet Classic', 'karat': '18k', 'weight': 12.0, 'price': 1850, 'featured': True},
            {'category': 'bracelets', 'name': 'Cuban Link Bracelet', 'karat': '22k', 'weight': 20.0, 'price': 3100},
            {'category': 'bracelets', 'name': 'Bangle Set (3 Pieces)', 'karat': '22k', 'weight': 35.0, 'price': 5200, 'discount': 4800},
            {'category': 'bracelets', 'name': 'Charm Bracelet', 'karat': '18k', 'weight': 10.0, 'price': 1450},
            {'category': 'bracelets', 'name': 'Cuff Bracelet Wide', 'karat': '21k', 'weight': 25.0, 'price': 3600},
            
            # Earrings
            {'category': 'earrings', 'name': 'Classic Hoop Earrings', 'karat': '22k', 'weight': 8.0, 'price': 1200, 'featured': True},
            {'category': 'earrings', 'name': 'Diamond Stud Earrings', 'karat': '18k', 'weight': 3.5, 'price': 950, 'discount': 850},
            {'category': 'earrings', 'name': 'Drop Chandelier Earrings', 'karat': '22k', 'weight': 12.0, 'price': 1800},
            {'category': 'earrings', 'name': 'Huggie Earrings Small', 'karat': '18k', 'weight': 4.0, 'price': 580},
            {'category': 'earrings', 'name': 'Threader Earrings Long', 'karat': '21k', 'weight': 5.0, 'price': 720},
            
            # Pendants
            {'category': 'pendants', 'name': 'Heart Pendant Classic', 'karat': '22k', 'weight': 6.0, 'price': 920, 'featured': True},
            {'category': 'pendants', 'name': 'Cross Pendant Large', 'karat': '22k', 'weight': 8.0, 'price': 1200},
            {'category': 'pendants', 'name': 'Initial Letter Pendant', 'karat': '18k', 'weight': 4.0, 'price': 580},
            {'category': 'pendants', 'name': 'Evil Eye Charm', 'karat': '18k', 'weight': 3.0, 'price': 450, 'discount': 380},
            {'category': 'pendants', 'name': 'Medallion Pendant Vintage', 'karat': '21k', 'weight': 10.0, 'price': 1450},
            
            # Sets
            {'category': 'sets', 'name': 'Bridal Set Complete', 'karat': '22k', 'weight': 80.0, 'price': 12000, 'discount': 10800, 'featured': True},
            {'category': 'sets', 'name': 'Everyday Essentials Set', 'karat': '18k', 'weight': 25.0, 'price': 3600},
            {'category': 'sets', 'name': 'Party Glam Set', 'karat': '22k', 'weight': 45.0, 'price': 6800},
        ]
        
        for prod_data in products_data:
            slug = prod_data['name'].lower().replace(' ', '-').replace('"', '').replace('(', '').replace(')', '')
            
            product, created = Product.objects.get_or_create(
                slug=slug,
                defaults={
                    'category': categories[prod_data['category']],
                    'name': prod_data['name'],
                    'description': f"Beautiful {prod_data['karat']} gold {prod_data['name']}. Weight: {prod_data['weight']}g. Perfect for any occasion. Authentic certified gold with premium craftsmanship.",
                    'karat': prod_data['karat'],
                    'weight_grams': Decimal(str(prod_data['weight'])),
                    'price': Decimal(str(prod_data['price'])),
                    'discount_price': Decimal(str(prod_data.get('discount'))) if prod_data.get('discount') else None,
                    'is_featured': prod_data.get('featured', False),
                    'availability': 'in_stock',
                    'is_active': True,
                }
            )
            status = 'Created' if created else 'Exists'
            self.stdout.write(f'  {status}: {product.name}')
        
        total_cats = Category.objects.count()
        total_prods = Product.objects.count()
        featured = Product.objects.filter(is_featured=True).count()
        
        self.stdout.write(self.style.SUCCESS(f'\n✓ Done! {total_cats} categories, {total_prods} products ({featured} featured)'))
