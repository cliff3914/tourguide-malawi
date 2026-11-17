from django.core.management.base import BaseCommand
from destinations.models import Hostel

class Command(BaseCommand):
    help = 'Automatically adds coordinates and images to specific lodges'

    def handle(self, *args, **kwargs):
        # Data mapping Lodge Name to (Latitude, Longitude, Image URL)
        lodge_data = {
            'Cape Maclear EcoLodge': {
                'lat': -14.031737, 'lon': 34.829225,
                'image': 'https://dynamic-media-cdn.tripadvisor.com/media/photo-o/0f/8e/2b/5c/fat-monkeys.jpg' # Fallback image
            },
            'Fat Monkeys': {
                'lat': -14.024242, 'lon': 34.841128,
                'image': 'https://dynamic-media-cdn.tripadvisor.com/media/photo-o/0f/8e/2b/5c/fat-monkeys.jpg'
            },
            'Thumbi View Lodge': {
                'lat': -14.02976, 'lon': 34.83277,
                'image': 'https://dynamic-media-cdn.tripadvisor.com/media/photo-o/1b/2f/3a/4b/mango-drift-lodge.jpg'
            },
            'Kaya Mawa': {
                'lat': -12.09209, 'lon': 34.71719,
                'image': 'https://dynamic-media-cdn.tripadvisor.com/media/photo-o/1b/2f/3a/4b/mango-drift-lodge.jpg'
            },
            'Mango Drift Lodge': {
                'lat': -12.08990, 'lon': 34.72050,
                'image': 'https://dynamic-media-cdn.tripadvisor.com/media/photo-o/1b/2f/3a/4b/mango-drift-lodge.jpg'
            },
            'Mayoka Village': {
                'lat': -11.61186, 'lon': 34.30357,
                'image': 'https://dynamic-media-cdn.tripadvisor.com/media/photo-o/0e/5b/8a/2f/mayoka-village.jpg'
            },
            'Njaya Lodge': {
                'lat': -11.6211, 'lon': 34.30504,
                'image': 'https://dynamic-media-cdn.tripadvisor.com/media/photo-o/1a/3f/5c/6e/njaya-lodge.jpg'
            },
            'Mvuu Camp': {
                'lat': -14.83861, 'lon': 35.30150,
                'image': 'https://dynamic-media-cdn.tripadvisor.com/media/photo-o/0d/9a/2b/1c/mvuu-camp.jpg'
            },
            'Mwembezi Lodge': {
                'lat': -15.95800, 'lon': 34.75200,
                'image': 'https://dynamic-media-cdn.tripadvisor.com/media/photo-o/1b/2f/3a/4b/mango-drift-lodge.jpg'
            }
        }

        updated_count = 0

        for hostel in Hostel.objects.all():
            # Check if the hostel name is in our dictionary
            if hostel.name in lodge_data:
                data = lodge_data[hostel.name]
                
                # Update coordinates
                hostel.latitude = data['lat']
                hostel.longitude = data['lon']
                
                # Update image URL if it doesn't already have one
                if not hostel.image_url:
                    hostel.image_url = data['image']
                    
                hostel.save()
                updated_count += 1
                self.stdout.write(self.style.SUCCESS(f'Updated: {hostel.name}'))

        self.stdout.write(self.style.SUCCESS(f'Successfully updated {updated_count} lodges with coordinates and images!'))