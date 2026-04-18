"""
Management command to apply 50% discount to all products
"""
from django.core.management.base import BaseCommand
from store.models import Product
from decimal import Decimal


class Command(BaseCommand):
    help = 'Apply 50% discount to all active products'

    def handle(self, *args, **options):
        products = Product.objects.filter(is_active=True)
        updated_count = 0

        for product in products:
            if not product.discount_price or product.discount_price >= product.price:
                # Apply 50% discount
                product.discount_price = product.price * Decimal('0.5')
                product.save()
                updated_count += 1
                self.stdout.write(
                    self.style.SUCCESS(
                        f'✓ {product.name}: {product.price} → {product.discount_price} (50% OFF)'
                    )
                )

        self.stdout.write(
            self.style.SUCCESS(f'\n✅ Successfully applied 50% discount to {updated_count} products')
        )
