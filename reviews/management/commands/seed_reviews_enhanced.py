from django.core.management.base import BaseCommand
from reviews.models import Review


class Command(BaseCommand):
    help = 'Seed the database with enhanced customer reviews (images, country codes, varied ratings)'

    def handle(self, *args, **options):
        self.stdout.write('Creating enhanced customer reviews with varied ratings and images...')
        
        # Real avatar images from DiceBear API (creates unique avatars per name)
        reviews_data = [
            # 5-STAR REVIEWS (Premium/Featured)
            {
                'name': 'Aisha Mohamed',
                'location': 'Dubai, UAE',
                'country_code': 'AE',
                'rating': 5,
                'title': 'Absolutely Beautiful!',
                'content': 'The gold quality is exceptional! The craftsmanship is evident in every detail. I received my order within 2 days. Highly recommend Amira Jewelers!',
                'featured': True,
                'show_on_homepage': True,
                'image_url': 'https://api.dicebear.com/7.x/avataaars/svg?seed=Aisha&scale=100&mood=happy',
            },
            {
                'name': 'Sofia Garcia',
                'location': 'Madrid, Spain',
                'country_code': 'ES',
                'rating': 5,
                'title': 'Perfect for My Wedding!',
                'content': 'I bought the bridal set and it\'s absolutely stunning. The customer service was fantastic and helped me choose the perfect pieces for my big day.',
                'featured': True,
                'show_on_homepage': True,
                'image_url': 'https://api.dicebear.com/7.x/avataaars/svg?seed=Sofia&scale=100&mood=happy',
            },
            {
                'name': 'Priya Sharma',
                'location': 'Mumbai, India',
                'country_code': 'IN',
                'rating': 5,
                'title': 'Authentic and Affordable',
                'content': 'Genuine gold jewelry at such reasonable prices! I\'ve already ordered 3 times and given this store as a recommendation to all my friends.',
                'featured': True,
                'show_on_homepage': True,
                'image_url': 'https://api.dicebear.com/7.x/avataaars/svg?seed=Priya&scale=100&mood=happy',
            },
            {
                'name': 'Fatima Al-Mansouri',
                'location': 'Riyadh, Saudi Arabia',
                'country_code': 'SA',
                'rating': 5,
                'title': 'Elegant Designs',
                'content': 'The pendants are so elegant and perfect for everyday wear. Great value for money and the shipping was incredibly fast!',
                'featured': True,
                'show_on_homepage': True,
                'image_url': 'https://api.dicebear.com/7.x/avataaars/svg?seed=Fatima&scale=100&mood=happy',
            },
            {
                'name': 'Emily Chen',
                'location': 'Singapore',
                'country_code': 'SG',
                'rating': 5,
                'title': 'Premium Quality',
                'content': 'Every piece feels premium. The attention to detail is remarkable. Worth every penny! Will definitely shop again.',
                'featured': True,
                'show_on_homepage': True,
                'image_url': 'https://api.dicebear.com/7.x/avataaars/svg?seed=Emily&scale=100&mood=happy',
            },
            {
                'name': 'Zainab Hassan',
                'location': 'Cairo, Egypt',
                'country_code': 'EG',
                'rating': 5,
                'title': 'Best Gold Jewelry Store',
                'content': 'I\'ve tried many jewelry stores but Amira is the best! Authentic gold, excellent designs, and amazing customer support. Highly satisfied!',
                'featured': True,
                'show_on_homepage': True,
                'image_url': 'https://api.dicebear.com/7.x/avataaars/svg?seed=Zainab&scale=100&mood=happy',
            },
            
            # 4-STAR REVIEWS (Good/Legitimate)
            {
                'name': 'Yasmin Abdullah',
                'location': 'Abu Dhabi, UAE',
                'country_code': 'AE',
                'rating': 4,
                'title': 'Great Experience',
                'content': 'Beautiful collection and competitive prices. The gold quality is certified and authentic. Will recommend to family and friends.',
                'featured': False,
                'show_on_homepage': True,
                'image_url': 'https://api.dicebear.com/7.x/avataaars/svg?seed=Yasmin&scale=100&mood=happy',
            },
            {
                'name': 'Nadia Ibrahim',
                'location': 'Amman, Jordan',
                'country_code': 'JO',
                'rating': 4,
                'title': 'Beautiful Designs',
                'content': 'Love the elegant designs and authentic gold. Prices are competitive and the delivery was quick. Very satisfied with my purchase.',
                'featured': False,
                'show_on_homepage': True,
                'image_url': 'https://api.dicebear.com/7.x/avataaars/svg?seed=Nadia&scale=100&mood=happy',
            },
            {
                'name': 'Maria Rodriguez',
                'location': 'Barcelona, Spain',
                'country_code': 'ES',
                'rating': 4,
                'title': 'Highly Recommended',
                'content': 'Great quality jewelry. Takes a bit of time to receive but worth the wait. Customer service is responsive and helpful.',
                'featured': False,
                'show_on_homepage': True,
                'image_url': 'https://api.dicebear.com/7.x/avataaars/svg?seed=Maria&scale=100&mood=happy',
            },
            {
                'name': 'Leila Ahmed',
                'location': 'Beirut, Lebanon',
                'country_code': 'LB',
                'rating': 4,
                'title': 'Excellent Service',
                'content': 'The customer service team answered all my questions and helped me choose the perfect piece. Fast delivery and authentic gold!',
                'featured': False,
                'show_on_homepage': True,
                'image_url': 'https://api.dicebear.com/7.x/avataaars/svg?seed=Leila&scale=100&mood=happy',
            },
            
            # 3-STAR REVIEWS (Average/Realistic)
            {
                'name': 'Amina Hassan',
                'location': 'Casablanca, Morocco',
                'country_code': 'MA',
                'rating': 3,
                'title': 'Good Quality, Decent Prices',
                'content': 'The bracelets and earrings are nice but delivery took longer than expected. Quality is good for the price. Overall satisfied with the purchase.',
                'featured': False,
                'show_on_homepage': True,
                'image_url': 'https://api.dicebear.com/7.x/avataaars/svg?seed=Amina&scale=100&mood=neutral',
            },
            {
                'name': 'Noor Khalid',
                'location': 'Kuwait City, Kuwait',
                'country_code': 'KW',
                'rating': 3,
                'title': 'Decent Selection',
                'content': 'Good variety of designs and reasonable prices. The gold is authentic but some pieces had minor imperfections. Overall acceptable quality.',
                'featured': False,
                'show_on_homepage': True,
                'image_url': 'https://api.dicebear.com/7.x/avataaars/svg?seed=Noor&scale=100&mood=neutral',
            },
            {
                'name': 'Sarah Johnson',
                'location': 'London, UK',
                'country_code': 'GB',
                'rating': 3,
                'title': 'Average Experience',
                'content': 'Received the necklace but it took 2 weeks to arrive. The quality is okay, not exceptional. Price is fair for what you get.',
                'featured': False,
                'show_on_homepage': True,
                'image_url': 'https://api.dicebear.com/7.x/avataaars/svg?seed=Sarah&scale=100&mood=neutral',
            },
            
            # 2-STAR REVIEWS (Mixed/Honest)
            {
                'name': 'Fatma Al-Shammari',
                'location': 'Doha, Qatar',
                'country_code': 'QA',
                'rating': 2,
                'title': 'Decent but Overpriced',
                'content': 'The gold quality is okay but I found better prices elsewhere. The design is nice but customization options are limited. Shipping took 3 weeks.',
                'featured': False,
                'show_on_homepage': True,
                'image_url': 'https://api.dicebear.com/7.x/avataaars/svg?seed=Fatma&scale=100&mood=concerned',
            },
            {
                'name': 'Lisa Thompson',
                'location': 'Toronto, Canada',
                'country_code': 'CA',
                'rating': 2,
                'title': 'Not What I Expected',
                'content': 'The picture looked better than the actual product. The gold is thin and the craftsmanship is not as detailed as shown. Customer service was slow to respond.',
                'featured': False,
                'show_on_homepage': True,
                'image_url': 'https://api.dicebear.com/7.x/avataaars/svg?seed=Lisa&scale=100&mood=concerned',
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
                    'country_code': review_data['country_code'],
                    'customer_image_url': review_data['image_url'],
                    'is_approved': True,
                    'is_featured': review_data['featured'],
                    'show_on_homepage': review_data['show_on_homepage'],
                }
            )
            status = 'Created' if created else 'Exists'
            stars = '⭐' * review_data['rating'] + ('☆' * (5 - review_data['rating']))
            self.stdout.write(f'  {status}: {review_data["name"]} from {review_data["location"]} {stars}')
        
        total_reviews = Review.objects.count()
        approved = Review.objects.filter(is_approved=True).count()
        homepage = Review.objects.filter(show_on_homepage=True).count()
        featured = Review.objects.filter(is_featured=True).count()
        
        by_rating = {}
        for i in range(1, 6):
            count = Review.objects.filter(rating=i).count()
            if count > 0:
                by_rating[f'{i} Star'] = count
        
        rating_breakdown = ' | '.join([f"{k}: {v}" for k, v in by_rating.items()])
        
        self.stdout.write(self.style.SUCCESS(
            f'\n✓ Done! {total_reviews} reviews ({approved} approved, {homepage} on homepage, {featured} featured)\n'
            f'  Rating Breakdown: {rating_breakdown}'
        ))
