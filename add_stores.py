#!/usr/bin/env python
"""Add store locations to the database"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'amina_jewelers.settings')
django.setup()

from dashboard.models import StoreLocation

# Clear any existing locations
StoreLocation.objects.all().delete()

# Add the three store locations
stores = [
    {
        'city': 'Giza',
        'country': 'Egypt',
        'venue': 'Zamzam Mall',
        'address': 'Tower 1, Zamzam Mall, Al-Hosary Square',
        'phone': '+20-2-XXXX-XXXX',
        'order': 0,
    },
    {
        'city': 'Dubai',
        'country': 'UAE',
        'venue': 'Gold Centre Building, Deira',
        'address': '5th Floor, Zone 4, Shop 132A, Gold Centre Building, Deira',
        'phone': '+971-4-XXXX-XXXX',
        'order': 1,
    },
    {
        'city': 'Cairo',
        'country': 'Egypt',
        'venue': 'Nasr City',
        'address': 'Mustafa El Nahas, Next to KFC, Nasr City',
        'phone': '+20-2-XXXX-XXXX',
        'order': 2,
    }
]

for store_data in stores:
    store = StoreLocation.objects.create(
        city=store_data['city'],
        country=store_data['country'],
        venue=store_data['venue'],
        address=store_data['address'],
        phone=store_data['phone'],
        is_active=True,
        order=store_data['order'],
    )
    print(f"✓ Created store: {store}")

print(f"\n✓ Total stores created: {StoreLocation.objects.count()}")
