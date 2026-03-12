from django.core.management.base import BaseCommand
from salon.models import Service, Staff, Gallery, Testimonial
from django.core.files.base import ContentFile
import random
import urllib.request

class Command(BaseCommand):
    help = 'Add demo data for Sirena Nail Studio'

    def handle(self, *args, **kwargs):
        # Demo Services
        services = [
            # Natural Nails
            {
                'name': 'Basic Manicure',
                'description': 'Classic manicure with shaping, cuticle care, and polish.',
                'price': 25.00,
                'duration': 30,
                'category': 'natural_nails',
                'is_featured': True,
            },
            {
                'name': 'Gel Manicure',
                'description': 'Long-wear gel manicure with a glossy finish.',
                'price': 35.00,
                'duration': 45,
                'category': 'natural_nails',
                'is_featured': False,
            },
            {
                'name': 'Basic Pedicure',
                'description': 'Soothing pedicure with exfoliation and polish.',
                'price': 40.00,
                'duration': 45,
                'category': 'natural_nails',
                'is_featured': False,
            },
            {
                'name': 'Gel Pedicure',
                'description': 'Gel pedicure for extra shine and wear.',
                'price': 50.00,
                'duration': 60,
                'category': 'natural_nails',
                'is_featured': True,
            },
            {
                'name': 'Designs',
                'description': 'Custom designs to elevate your manicure or pedicure.',
                'price': 15.00,
                'duration': 20,
                'category': 'natural_nails',
                'is_featured': False,
            },
            # Nail Enhancements
            {
                'name': 'Acrylic Full Set',
                'description': 'Durable acrylic full set for length and style.',
                'price': 65.00,
                'duration': 75,
                'category': 'nail_enhancements',
                'is_featured': True,
            },
            {
                'name': 'Hard Gel',
                'description': 'Strong hard gel overlay for added strength.',
                'price': 60.00,
                'duration': 70,
                'category': 'nail_enhancements',
                'is_featured': False,
            },
            {
                'name': 'Gel X',
                'description': 'Lightweight Gel X extensions for a natural look.',
                'price': 70.00,
                'duration': 75,
                'category': 'nail_enhancements',
                'is_featured': False,
            },
            {
                'name': 'Builder Gel',
                'description': 'Builder gel to add structure and strength.',
                'price': 55.00,
                'duration': 60,
                'category': 'nail_enhancements',
                'is_featured': False,
            },
            {
                'name': 'Rubber Gel',
                'description': 'Flexible rubber gel for a resilient overlay.',
                'price': 55.00,
                'duration': 60,
                'category': 'nail_enhancements',
                'is_featured': False,
            },
            {
                'name': 'Refill',
                'description': 'Maintenance refill for existing enhancements.',
                'price': 45.00,
                'duration': 50,
                'category': 'nail_enhancements',
                'is_featured': False,
            },
            # Kids Services
            {
                'name': 'Kids Manicure',
                'description': 'Gentle manicure for kids 12 and under.',
                'price': 15.00,
                'duration': 20,
                'category': 'kids_services',
                'is_featured': False,
            },
            {
                'name': 'Kids Pedicure',
                'description': 'Relaxing pedicure for kids 12 and under.',
                'price': 20.00,
                'duration': 25,
                'category': 'kids_services',
                'is_featured': False,
            },
            {
                'name': 'Kids Mani & Pedi',
                'description': 'Combo manicure and pedicure for kids 12 and under.',
                'price': 30.00,
                'duration': 40,
                'category': 'kids_services',
                'is_featured': False,
            },
        ]
        Service.objects.all().delete()
        for s in services:
            Service.objects.create(**s)

        # Demo Staff
        staff_members = [
            {
                'name': 'Anny',
                'position': 'Veteran Nail Technician',
                'bio': 'Anny specializes in creative nail art and has over 8 years of experience.',
                'specialties': 'Nail Art, Gel Polish, Manicure',
                'experience_years': 8,
            },
            {
                'name': 'Julie',
                'position': 'Veteran Nail Technician',
                'bio': 'Julie is known for her attention to detail and relaxing pedicures.',
                'specialties': 'Pedicure, Acrylic, Paraffin',
                'experience_years': 6,
            },
            {
                'name': 'Erika',
                'position': 'Veteran Nail Technician',
                'bio': 'Erika brings creativity and care to every client.',
                'specialties': 'Manicure, Nail Art',
                'experience_years': 4,
            },
            {
                'name': 'Issy',
                'position': 'Veteran Hair Specialist',
                'bio': 'Issy is a veteran hair specialist with over 10 years of experience in creating stunning hairstyles.',
                'specialties': 'Hair Styling, Haircuts, Hair Treatments',
                'experience_years': 10,
            },
        ]
        Staff.objects.all().delete()
        for s in staff_members:
            Staff.objects.create(**s)

        # Demo Gallery with images
        Gallery.objects.all().delete()
        
        # URLs for nail art images - using Picsum Photos for guaranteed different images
        # Each item gets a unique random image by using different seed numbers
        gallery_images = [
            {
                'title': 'Nail Art #1',
                'description': 'Elegant gold and white nail art design.',
                'category': 'Signature',
                'is_featured': True,
                'image_url': 'https://images.pexels.com/photos/704815/pexels-photo-704815.jpeg',
            },
            {
                'title': 'Nail Art #2',
                'description': 'Beautiful floral nail art with delicate patterns.',
                'category': 'Signature',
                'is_featured': True,
                'image_url': 'https://images.pexels.com/photos/994173/pexels-photo-994173.jpeg',
            },
            {
                'title': 'Nail Art #3',
                'description': 'Modern geometric nail art design.',
                'category': 'Signature',
                'is_featured': True,
                'image_url': 'https://i.pinimg.com/1200x/33/ac/f9/33acf902fce0551adacb32d24bb7f75d.jpg',
            },
            {
                'title': 'Nail Art #4',
                'description': 'Classic French manicure with a twist.',
                'category': 'Classic',
                'is_featured': False,
                'image_url': 'https://i.pinimg.com/736x/fc/d5/67/fcd5676dfd26c577859e531c31844653.jpg',
            },
            {
                'title': 'Nail Art #5',
                'description': 'Bold and vibrant nail art design.',
                'category': 'Bold',
                'is_featured': False,
                'image_url': 'https://i.pinimg.com/736x/e5/de/48/e5de4808fe96e9af357eeadf4257fb4d.jpg',
            },
            {
                'title': 'Nail Art #6',
                'description': 'Sophisticated ombre nail art.',
                'category': 'Ombre',
                'is_featured': False,
                'image_url': 'https://i.pinimg.com/736x/01/84/fb/0184fbddd6d2e0290941a9f0a2610ed0.jpg',
            },
        ]
        
        for i, gallery_data in enumerate(gallery_images, 1):
            try:
                # Download image from URL
                image_url = gallery_data.pop('image_url')
                req = urllib.request.Request(image_url, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req, timeout=10) as response:
                    image_data = response.read()
                
                # Create gallery item with image
                gallery_item = Gallery(
                    title=gallery_data['title'],
                    description=gallery_data['description'],
                    category=gallery_data['category'],
                    is_featured=gallery_data['is_featured'],
                )
                # Use timestamp in filename to avoid browser cache issues
                import time
                timestamp = int(time.time())
                gallery_item.image.save(
                    f'nail_art_{i}_{timestamp}.jpg',
                    ContentFile(image_data),
                    save=True
                )
                self.stdout.write(self.style.SUCCESS(f'Created {gallery_data["title"]} with image from {image_url[:50]}...'))
            except Exception as e:
                # If image download fails, create without image
                self.stdout.write(self.style.WARNING(f'Could not download image for {gallery_data["title"]}: {e}'))
                Gallery.objects.create(**gallery_data)

        # Demo Testimonials
        testimonials = [
            {
                'customer_name': 'Angie G.',
                'rating': 5,
                'comment': 'Absolutely loved my signature nails! The staff is so friendly and talented.',
                'is_featured': True,
            },
            {
                'customer_name': 'Francesca C.',
                'rating': 5,
                'comment': 'Great experience, relaxing atmosphere, and beautiful results.',
                'is_featured': True,
            },
            {
                'customer_name': 'Arcadia E.',
                'rating': 5,
                'comment': 'The best nail salon in town! Highly recommend the gel polish.',
                'is_featured': True,
            },
            {
                'customer_name': 'Maria M.',
                'rating': 5,
                'comment': 'My go-to place for creative nail art. Love the elegant theme!',
                'is_featured': False,
            },
        ]
        Testimonial.objects.all().delete()
        for t in testimonials:
            Testimonial.objects.create(**t)

        self.stdout.write(self.style.SUCCESS('Demo data added successfully!')) 