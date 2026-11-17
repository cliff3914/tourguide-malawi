from django.core.management.base import BaseCommand
from destinations.models import CarRental

class Command(BaseCommand):
    help = 'Clears old cars and seeds real car rental companies'

    def handle(self, *args, **kwargs):
        CarRental.objects.all().delete()

        cars = [
            {
                'company_name': 'Petersons Car Rentals',
                'contact_phone': '+265 997979011',
                'name': 'Honda Fit',
                'car_type': 'sedan',
                'price_per_day': 40000,
                'transmission': 'Automatic',
                'seats': 5,
                'location': 'Lilongwe / Blantyre',
                'image_url': '/static/images/cars/honda_fit.jpg'
            },
            {
                'company_name': 'Petersons Car Rentals',
                'contact_phone': '+265 997979011',
                'name': 'Toyota Fortuner',
                'car_type': 'suv',
                'price_per_day': 150000,
                'transmission': 'Automatic',
                'seats': 7,
                'location': 'Lilongwe / Blantyre',
                'image_url': '/static/images/cars/toyota_fortuner.jpg'
            },
            {
                'company_name': 'Petersons Car Rentals',
                'contact_phone': '+265 997979011',
                'name': 'Toyota Hilux',
                'car_type': 'pickup',
                'price_per_day': 90000,
                'transmission': 'Manual',
                'seats': 5,
                'location': 'Lilongwe / Blantyre',
                'image_url': '/static/images/cars/toyota_hilux.jpg'
            },
            {
                'company_name': 'Petersons Car Rentals',
                'contact_phone': '+265 997979011',
                'name': 'Toyota Noah',
                'car_type': 'minivan',
                'price_per_day': 65000,
                'transmission': 'Automatic',
                'seats': 7,
                'location': 'Lilongwe / Blantyre',
                'image_url': '/static/images/cars/toyota_noah.jpg'
            },
            {
                'company_name': 'Zex One Car Hire',
                'contact_phone': '+265 999264451 / +265 888691428',
                'name': 'Nissan Note',
                'car_type': 'sedan',
                'price_per_day': 45000,
                'transmission': 'Automatic',
                'seats': 5,
                'location': 'Lilongwe',
                'image_url': '/static/images/cars/nissan_note.jpg'
            },
            {
                'company_name': 'Zex One Car Hire',
                'contact_phone': '+265 999264451 / +265 888691428',
                'name': 'Honda Fit',
                'car_type': 'sedan',
                'price_per_day': 45000,
                'transmission': 'Automatic',
                'seats': 5,
                'location': 'Lilongwe',
                'image_url': '/static/images/cars/honda_fit.jpg'
            }
        ]

        for car in cars:
            CarRental.objects.create(
                company_name=car['company_name'],
                contact_phone=car['contact_phone'],
                name=car['name'],
                car_type=car['car_type'],
                price_per_day=car['price_per_day'],
                transmission=car['transmission'],
                seats=car['seats'],
                location=car['location'],
                image_url=car['image_url']
            )

        self.stdout.write(self.style.SUCCESS('Successfully updated all cars!'))