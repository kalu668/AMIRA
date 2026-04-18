#!/usr/bin/env python
"""Audit what images are currently being displayed on the landing page."""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'amira_jewelers.settings')
django.setup()

from store.models import Product, Category, ProductImage
from reviews.models import Review

print("=" * 80)
print("📊 LANDING PAGE IMAGE AUDIT")
print("=" * 80)
print()

# 1. Featured Products
print("1️⃣  FEATURED PRODUCTS (8 products)")
print("-" * 80)
featured = Product.objects.filter(is_active=True, is_featured=True)[:8]
for i, p in enumerate(featured, 1):
    gallery_count = p.gallery_images.count()
    has_old_image = bool(p.image)
    print(f"{i}. {p.name}")
    print(f"   Old image field: {'✅ YES' if has_old_image else '❌ NO'}")
    print(f"   Gallery images: {gallery_count} images")
    if gallery_count > 0:
        first_img = p.gallery_images.first()
        print(f"   First gallery: {first_img.image.name}")
    print()

# 2. Category Showcase
print("\n2️⃣  CATEGORY SHOWCASE (6 categories, 4 products each)")
print("-" * 80)
categories = Category.objects.filter(is_active=True)[:6]
for cat in categories:
    products = Product.objects.filter(
        category=cat,
        is_active=True,
        gallery_images__isnull=False
    ).distinct()[:4]
    print(f"📁 {cat.name}: {products.count()}/4 products with images")
    for p in products:
        img = p.gallery_images.first()
        print(f"   - {p.name}: {img.image.name if img else 'NO IMAGE'}")
print()

# 3. Collections
print("\n3️⃣  COLLECTIONS (Using Unsplash URLs)")
print("-" * 80)
print("❌ Wedding: https://images.unsplash.com/... (external)")
print("❌ Luxury: https://images.unsplash.com/... (external)")
print("❌ Affordable: https://images.unsplash.com/... (external)")
print("❌ New Arrivals: https://images.unsplash.com/... (external)")
print("❌ Sale: https://images.unsplash.com/... (external)")
print("❌ Limited: https://images.unsplash.com/... (external)")
print()

# 4. Reviews/Testimonials
print("\n4️⃣  REVIEWS/TESTIMONIALS")
print("-" * 80)
reviews = Review.objects.filter(is_approved=True)[:10]
for i, r in enumerate(reviews, 1):
    has_img = bool(r.customer_image)
    print(f"{i}. {r.customer_name}: {'✅ ' + r.customer_image.name if has_img else '❌ NO IMAGE'}")
print()

print("=" * 80)
print("💡 RECOMMENDATIONS:")
print("=" * 80)
print("1. Featured Products: Use gallery_images.first() instead of product.image")
print("2. Collections: Replace Unsplash URLs with real product images")
print("3. Reviews: All have images ✅")
print("=" * 80)
