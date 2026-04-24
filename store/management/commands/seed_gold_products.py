"""
Management command to seed gold jewelry products for AMIRA
This adds a variety of gold products with descriptions, prices, and categories
"""
from django.core.management.base import BaseCommand
from store.models import Product, Category
from decimal import Decimal
import random


class Command(BaseCommand):
    help = 'Seeds the database with diverse gold jewelry products'

    def add_arguments(self, parser):
        parser.add_argument(
            '--count',
            type=int,
            default=50,
            help='Number of products to create (default: 50)'
        )

    def handle(self, *args, **kwargs):
        count = kwargs['count']
        self.stdout.write(f'Creating {count} gold jewelry products...\n')

        # Ensure categories exist
        categories_data = [
            {'name': 'Rings', 'description': 'Gold rings for every occasion'},
            {'name': 'Necklaces', 'description': 'Elegant gold necklaces'},
            {'name': 'Bracelets', 'description': 'Beautiful gold bracelets'},
            {'name': 'Earrings', 'description': 'Stunning gold earrings'},
            {'name': 'Pendants', 'description': 'Gold pendants and charms'},
            {'name': 'Bangles', 'description': 'Traditional gold bangles'},
            {'name': 'Chains', 'description': 'Gold chains in various styles'},
            {'name': 'Watches', 'description': 'Luxury gold watches'},
        ]

        categories = {}
        for cat_data in categories_data:
            cat, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            categories[cat_data['name']] = cat
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ Created category: {cat.name}'))

        # Product templates with realistic data
        product_templates = [
            # Rings
            {'name': 'Classic Wedding Band', 'category': 'Rings', 'weight_range': (3, 6), 'price_multiplier': 1.2, 'tags': 'wedding,classic,mens,womens'},
            {'name': 'Diamond Solitaire Ring', 'category': 'Rings', 'weight_range': (4, 7), 'price_multiplier': 2.5, 'tags': 'engagement,luxury,diamond'},
            {'name': 'Vintage Signet Ring', 'category': 'Rings', 'weight_range': (8, 12), 'price_multiplier': 1.8, 'tags': 'vintage,mens,classic'},
            {'name': 'Eternity Ring', 'category': 'Rings', 'weight_range': (3, 5), 'price_multiplier': 2.0, 'tags': 'wedding,womens,luxury'},
            {'name': 'Statement Ring', 'category': 'Rings', 'weight_range': (6, 10), 'price_multiplier': 1.5, 'tags': 'modern,womens'},

            # Necklaces
            {'name': 'Pearl Pendant Necklace', 'category': 'Necklaces', 'weight_range': (8, 15), 'price_multiplier': 2.2, 'tags': 'luxury,womens,pearl'},
            {'name': 'Layered Chain Necklace', 'category': 'Necklaces', 'weight_range': (10, 18), 'price_multiplier': 1.6, 'tags': 'modern,womens'},
            {'name': 'Coin Necklace', 'category': 'Necklaces', 'weight_range': (12, 20), 'price_multiplier': 1.4, 'tags': 'classic,unisex'},
            {'name': 'Name Plate Necklace', 'category': 'Necklaces', 'weight_range': (8, 14), 'price_multiplier': 1.7, 'tags': 'personalized,womens'},
            {'name': 'Bar Necklace', 'category': 'Necklaces', 'weight_range': (5, 10), 'price_multiplier': 1.3, 'tags': 'minimalist,womens'},

            # Bracelets
            {'name': 'Tennis Bracelet', 'category': 'Bracelets', 'weight_range': (6, 12), 'price_multiplier': 3.0, 'tags': 'luxury,womens,diamond'},
            {'name': 'Cuban Link Bracelet', 'category': 'Bracelets', 'weight_range': (15, 30), 'price_multiplier': 1.6, 'tags': 'mens,classic,heavy'},
            {'name': 'Charm Bracelet', 'category': 'Bracelets', 'weight_range': (8, 14), 'price_multiplier': 1.8, 'tags': 'womens,personalized'},
            {'name': 'Rope Bracelet', 'category': 'Bracelets', 'weight_range': (10, 18), 'price_multiplier': 1.4, 'tags': 'unisex,classic'},
            {'name': 'Cuff Bracelet', 'category': 'Bracelets', 'weight_range': (12, 22), 'price_multiplier': 1.5, 'tags': 'womens,modern'},

            # Earrings
            {'name': 'Hoop Earrings', 'category': 'Earrings', 'weight_range': (3, 8), 'price_multiplier': 1.4, 'tags': 'womens,classic'},
            {'name': 'Stud Earrings', 'category': 'Earrings', 'weight_range': (1, 3), 'price_multiplier': 2.0, 'tags': 'womens,minimalist,diamond'},
            {'name': 'Drop Earrings', 'category': 'Earrings', 'weight_range': (4, 10), 'price_multiplier': 1.8, 'tags': 'womens,luxury'},
            {'name': 'Chandelier Earrings', 'category': 'Earrings', 'weight_range': (6, 12), 'price_multiplier': 2.5, 'tags': 'womens,luxury'},
            {'name': 'Huggie Earrings', 'category': 'Earrings', 'weight_range': (2, 5), 'price_multiplier': 1.6, 'tags': 'womens,modern'},

            # Pendants
            {'name': 'Heart Pendant', 'category': 'Pendants', 'weight_range': (2, 6), 'price_multiplier': 1.5, 'tags': 'womens,love'},
            {'name': 'Cross Pendant', 'category': 'Pendants', 'weight_range': (3, 8), 'price_multiplier': 1.4, 'tags': 'unisex,religious'},
            {'name': 'Initial Pendant', 'category': 'Pendants', 'weight_range': (2, 5), 'price_multiplier': 1.6, 'tags': 'personalized,unisex'},
            {'name': 'Evil Eye Pendant', 'category': 'Pendants', 'weight_range': (3, 7), 'price_multiplier': 1.7, 'tags': 'womens,protection'},
            {'name': 'Zodiac Pendant', 'category': 'Pendants', 'weight_range': (2, 6), 'price_multiplier': 1.5, 'tags': 'unisex,personalized'},

            # Bangles
            {'name': 'Plain Bangle', 'category': 'Bangles', 'weight_range': (10, 20), 'price_multiplier': 1.2, 'tags': 'womens,classic'},
            {'name': 'Carved Bangle', 'category': 'Bangles', 'weight_range': (12, 22), 'price_multiplier': 1.6, 'tags': 'womens,traditional'},
            {'name': 'Diamond Bangle', 'category': 'Bangles', 'weight_range': (15, 25), 'price_multiplier': 3.5, 'tags': 'womens,luxury,diamond'},
            {'name': 'Kada Bangle', 'category': 'Bangles', 'weight_range': (20, 40), 'price_multiplier': 1.4, 'tags': 'mens,traditional'},
            {'name': 'Flexible Bangle', 'category': 'Bangles', 'weight_range': (8, 16), 'price_multiplier': 1.5, 'tags': 'womens,modern'},

            # Chains
            {'name': 'Box Chain', 'category': 'Chains', 'weight_range': (5, 15), 'price_multiplier': 1.3, 'tags': 'unisex,classic'},
            {'name': 'Rope Chain', 'category': 'Chains', 'weight_range': (8, 20), 'price_multiplier': 1.5, 'tags': 'unisex,classic'},
            {'name': 'Cuban Link Chain', 'category': 'Chains', 'weight_range': (20, 50), 'price_multiplier': 1.8, 'tags': 'mens,luxury,heavy'},
            {'name': 'Figaro Chain', 'category': 'Chains', 'weight_range': (10, 25), 'price_multiplier': 1.4, 'tags': 'unisex,classic'},
            {'name': 'Snake Chain', 'category': 'Chains', 'weight_range': (6, 14), 'price_multiplier': 1.3, 'tags': 'womens,modern'},

            # Watches (luxury items)
            {'name': 'Classic Gold Watch', 'category': 'Watches', 'weight_range': (40, 80), 'price_multiplier': 5.0, 'tags': 'luxury,mens,womens'},
            {'name': 'Diamond Bezel Watch', 'category': 'Watches', 'weight_range': (50, 90), 'price_multiplier': 8.0, 'tags': 'luxury,diamond'},
        ]

        karats = ['24k', '22k', '21k', '18k', '14k']
        colors = ['yellow', 'white', 'rose', 'champagne']
        styles = ['classic', 'modern', 'vintage', 'minimalist', 'luxury']
        
        # Base gold price per gram (you can adjust)
        base_price_per_gram = Decimal('65.00')  # USD per gram

        created_count = 0
        for _ in range(count):
            # Random template
            template = random.choice(product_templates)
            
            # Variations
            karat = random.choice(karats)
            color = random.choice(colors)
            style = random.choice(styles)
            
            # Weight
            weight = Decimal(random.uniform(*template['weight_range'])).quantize(Decimal('0.01'))
            
            # Calculate price
            price = (weight * base_price_per_gram * Decimal(template['price_multiplier'])).quantize(Decimal('0.01'))
            
            # Add discount chance
            discount_price = None
            if random.random() < 0.2:  # 20% chance of discount
                discount_percent = Decimal(random.uniform(0.05, 0.20))  # 5-20% off
                discount_price = (price * (Decimal('1.0') - discount_percent)).quantize(Decimal('0.01'))
            
            # Create unique name
            name = f"{color.title()} Gold {template['name']} - {karat.upper()}"
            
            # Description
            description = f"Stunning {color} gold {template['name'].lower()} crafted from {karat} gold. "
            description += f"This {style} piece weighs {weight}g and is perfect for any occasion. "
            description += "Authenticity certificate included. "
            
            # Check if product already exists
            if Product.objects.filter(name=name).exists():
                continue
            
            # Create product
            product = Product.objects.create(
                category=categories[template['category']],
                name=name,
                description=description,
                karat=karat,
                gold_color=color,
                weight_grams=weight,
                style=style,
                tags=template['tags'],
                price=price,
                discount_price=discount_price,
                availability='in_stock',
                stock_quantity=random.randint(1, 20),
                is_featured=random.random() < 0.15,  # 15% are featured
                is_active=True,
            )
            
            created_count += 1
            
            # Show progress
            if created_count % 10 == 0:
                self.stdout.write(f'  Progress: {created_count}/{count} products created...')

        self.stdout.write(self.style.SUCCESS(f'\n✓ Successfully created {created_count} gold products!'))
        self.stdout.write(self.style.SUCCESS(f'✓ Categories: {len(categories)}'))
        self.stdout.write(self.style.WARNING('\nNote: Products are created without images.'))
        self.stdout.write(self.style.WARNING('Upload product images via Django admin to complete the setup.'))
