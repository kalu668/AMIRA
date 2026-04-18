from django.core.management.base import BaseCommand
from reviews.models import Review
from store.models import Product


class Command(BaseCommand):
    help = 'Seed the database with sample customer reviews from different countries'

    def handle(self, *args, **options):
        self.stdout.write('Creating customer reviews...')
        
        reviews_data = [
            {
                'name': 'Aisha Mohamed',
                'location': 'Dubai, UAE',
                'rating': 5,
                'title': 'Absolutely Beautiful!',
                'content': 'The gold quality is exceptional! The craftsmanship is evident in every detail. I received my order within 2 days. Highly recommend Amira Jewelers!',
                'featured': True,
                'show_on_homepage': True,
            },
            {
                'name': 'Sofia Garcia',
                'location': 'Madrid, Spain',
                'rating': 5,
                'title': 'Perfect for My Wedding!',
                'content': 'I bought the bridal set and it\'s absolutely stunning. The customer service was fantastic and helped me choose the perfect pieces for my big day.',
                'featured': True,
                'show_on_homepage': True,
            },
            {
                'name': 'Priya Sharma',
                'location': 'Mumbai, India',
                'rating': 5,
                'title': 'Authentic and Affordable',
                'content': 'Genuine gold jewelry at such reasonable prices! I\'ve already ordered 3 times and given this store as a recommendation to all my friends.',
                'featured': True,
                'show_on_homepage': True,
            },
            {
                'name': 'Fatima Al-Mansouri',
                'location': 'Riyadh, Saudi Arabia',
                'rating': 5,
                'title': 'Elegant Designs',
                'content': 'The pendants are so elegant and perfect for everyday wear. Great value for money and the shipping was incredibly fast!',
                'featured': True,
                'show_on_homepage': True,
            },
            {
                'name': 'Emily Chen',
                'location': 'Singapore',
                'rating': 5,
                'title': 'Premium Quality',
                'content': 'Every piece feels premium. The attention to detail is remarkable. Worth every penny! Will definitely shop again.',
                'featured': True,
                'show_on_homepage': True,
            },
            {
                'name': 'Zainab Hassan',
                'location': 'Cairo, Egypt',
                'rating': 5,
                'title': 'Best Gold Jewelry Store',
                'content': 'I\'ve tried many jewelry stores but Amira is the best! Authentic gold, excellent designs, and amazing customer support. Highly satisfied!',
                'featured': True,
                'show_on_homepage': True,
            },
            {
                'name': 'Yasmin Abdullah',
                'location': 'Abu Dhabi, UAE',
                'rating': 4,
                'title': 'Great Experience',
                'content': 'Beautiful collection and competitive prices. The gold quality is certified and authentic. Will recommend to family and friends.',
                'featured': False,
                'show_on_homepage': True,
            },
            {
                'name': 'Noor Khalid',
                'location': 'Kuwait City, Kuwait',
                'rating': 5,
                'title': 'Love the Variety',
                'content': 'So many beautiful designs to choose from! Each piece is unique and the prices are very reasonable for such high quality.',
                'featured': False,
                'show_on_homepage': True,
            },
            {
                'name': 'Leila Ahmed',
                'location': 'Beirut, Lebanon',
                'rating': 5,
                'title': 'Exceptional Service',
                'content': 'The customer service team answered all my questions and helped me choose the perfect piece. Fast delivery and authentic gold!',
                'featured': False,
                'show_on_homepage': True,
            },
            {
                'name': 'Amina Hassan',
                'location': 'Casablanca, Morocco',
                'rating': 5,
                'title': 'Stunning Collection',
                'content': 'The bracelets and earrings are gorgeous! I\'m impressed with the quality and design. Definitely a repeat customer!',
                'featured': False,
                'show_on_homepage': True,
            },
            {
                'name': 'Fatma Al-Shammari',
                'location': 'Doha, Qatar',
                'rating': 5,
                'title': 'Worth Every Dirham',
                'content': 'Premium quality at fair prices. The packaging is beautiful and the customer service is top-notch. Highly recommend!',
                'featured': False,
                'show_on_homepage': True,
            },
            {
                'name': 'Nadia Ibrahim',
                'location': 'Amman, Jordan',
                'rating': 4,
                'title': 'Beautiful Designs',
                'content': 'Love the elegant designs and authentic gold. Prices are competitive and the delivery was quick. Very satisfied with my purchase.',
                'featured': False,
                'show_on_homepage': True,
            },
        ]
        
        for review_data in reviews_data:
            review, created = Review.objects.get_or_create(
                customer_name=review_data['name'],
                customer_location=review_data['location'],
                defaults={
                    'rating': review_data['rating'],
                    'title': review_data['title'],
                    'content': review_data['content'],
                    'is_approved': True,
                    'is_featured': review_data['featured'],
                    'show_on_homepage': review_data['show_on_homepage'],
                }
            )
            status = 'Created' if created else 'Exists'
            self.stdout.write(f'  {status}: {review_data["name"]} from {review_data["location"]}')
        
        total_reviews = Review.objects.count()
        approved = Review.objects.filter(is_approved=True).count()
        homepage = Review.objects.filter(show_on_homepage=True).count()
        featured = Review.objects.filter(is_featured=True).count()
        
        self.stdout.write(self.style.SUCCESS(
            f'\n✓ Done! {total_reviews} reviews ({approved} approved, {homepage} on homepage, {featured} featured)'
        ))
