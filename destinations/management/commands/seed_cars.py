from django.core.management.base import BaseCommand
from destinations.models import CarRental

class Command(BaseCommand):
    help = 'Seeds sample car rentals'

    def handle(self, *args, **kwargs):
        cars = [
            {
                'name': 'Toyota Land Cruiser Prado',
                'car_type': 'suv',
                'price_per_day': 120000,
                'transmission': 'Automatic',
                'seats': 5,
                'location': 'Lilongwe',
                'image_url': 'https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Toyota Noah',
                'car_type': 'minivan',
                'price_per_day': 75000,
                'transmission': 'Automatic',
                'seats': 7,
                'location': 'Blantyre',
                'image_url': 'https://images.unsplash.com/photo-1549317661-bd32c8ce0db2?auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Toyota Hilux',
                'car_type': 'pickup',
                'price_per_day': 95000,
                'transmission': 'Manual',
                'seats': 5,
                'location': 'Mzuzu',
                'image_url': 'https://images.unsplash.com/photo-1551830820-330a71b99659?auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Toyota Corolla',
                'car_type': 'sedan',
                'price_per_day': 50000,
                'transmission': 'Automatic',
                'seats': 5,
                'location': 'Lilongwe',
                'image_url': 'https://images.unsplash.com/photo-1590362891991-f776e747a588?auto=format&fit=crop&w=800&q=80'
            }
        ]

        for car in cars:
            CarRental.objects.get_or_create(
                name=car['name'],
                defaults={
                    'car_type': car['car_type'],
                    'price_per_day': car['price_per_day'],
                    'transmission': car['transmission'],
                    'seats': car['seats'],
                    'location': car['location'],
                    'image_url': car['image_url']
                }
            )

        self.stdout.write(self.style.SUCCESS('Successfully added sample car rentals!'))