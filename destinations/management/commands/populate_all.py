from django.core.management.base import BaseCommand
from destinations.models import Destination, Hostel, RoomType, Activity, Restaurant

class Command(BaseCommand):
    help = 'Automatically creates sample lodges, rooms, activities, and restaurants for ALL destinations that lack them.'

    def handle(self, *args, **kwargs):
        destinations = Destination.objects.all()
        created_count = 0

        for dest in destinations:
            # 1. Ensure at least one Hostel & Room
            if not dest.hostels.exists():
                hostel = Hostel.objects.create(
                    destination=dest,
                    name=f"{dest.name} Eco-Lodge",
                    type='lodge',
                    price_per_night=85000,
                    description=f"A beautiful and comfortable lodge located right near {dest.name}.",
                    amenities="WiFi, Restaurant, Parking, Bar"
                )
                RoomType.objects.create(
                    hostel=hostel,
                    name="Standard Room",
                    price_per_night=85000,
                    capacity=2,
                    quantity_available=5
                )
                RoomType.objects.create(
                    hostel=hostel,
                    name="Deluxe Suite",
                    price_per_night=120000,
                    capacity=4,
                    quantity_available=2
                )
                created_count += 1

            # 2. Ensure at least one Activity
            if not dest.activities.exists():
                Activity.objects.create(
                    destination=dest,
                    name=f"Guided Tour of {dest.name}",
                    description=f"Explore the best sights and sounds of {dest.name} with a local guide.",
                    price=25000,
                    duration_hours=3
                )
                Activity.objects.create(
                    destination=dest,
                    name=f"Sunset Walk",
                    description=f"Enjoy a beautiful evening walk around {dest.name}.",
                    price=10000,
                    duration_hours=2
                )
                created_count += 1

            # 3. Ensure at least one Restaurant
            if not dest.restaurants.exists():
                Restaurant.objects.create(
                    destination=dest,
                    name=f"{dest.name} Bistro",
                    cuisine="Malawian & International",
                    menu="Grilled Chambo - MWK 15,000\nChicken & Chips - MWK 12,000\nNshima with Beef - MWK 10,000\nLocal Beers & Sodas"
                )
                created_count += 1

        self.stdout.write(self.style.SUCCESS(f'Successfully populated missing options for all destinations! Created {created_count} new items.'))