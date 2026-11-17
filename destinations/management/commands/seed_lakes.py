from django.core.management.base import BaseCommand
from destinations.models import Destination, Hostel, RoomType, Activity, Restaurant

class Command(BaseCommand):
    help = 'Adds lodges, activities, and restaurants to the Lake destinations'

    def handle(self, *args, **kwargs):
        data = {
            'Lake Malawi (Cape Maclear)': {
                'hostels': [
                    {'name': 'Cape Maclear EcoLodge', 'type': 'lodge', 'price': 120000, 'desc': 'Eco-friendly luxury on the lake shore.', 'amenities': 'WiFi, Pool, Beach Access, Restaurant', 'rooms': [('Lake View Chalet', 120000, 2)]},
                    {'name': 'Fat Monkeys', 'type': 'guesthouse', 'price': 45000, 'desc': 'Famous backpacker spot with great food.', 'amenities': 'WiFi, Bar, Restaurant', 'rooms': [('Standard Double', 45000, 2), ('Dorm Bed', 15000, 1)]},
                    {'name': 'Thumbi View Lodge', 'type': 'lodge', 'price': 65000, 'desc': 'Relaxed lodge overlooking Thumbi Island.', 'amenities': 'WiFi, Pool, Kayaks', 'rooms': [('Garden Room', 65000, 2), ('Lake Front Room', 85000, 2)]}
                ],
                'activities': [
                    ('Snorkeling & Kayaking', 'Explore the crystal clear waters of Lake Malawi.', 15000, 3),
                    ('Sunset Boat Cruise', 'Relax on a boat while watching the sun go down.', 25000, 2),
                    ('Visit Danforth Yachting', 'Enjoy sailing and water sports.', 30000, 4)
                ],
                'restaurants': [
                    ('The Funky Cichlid', 'Bar & Grill'),
                    ('Fat Monkeys Restaurant', 'Pizza & Local Dishes'),
                    ('Gecko Lounge', 'Seafood & Cocktails')
                ]
            },
            'Likoma Island': {
                'hostels': [
                    {'name': 'Kaya Mawa', 'type': 'lodge', 'price': 350000, 'desc': 'World-renowned luxury boutique lodge.', 'amenities': 'Private Beach, Spa, Pool, Fine Dining', 'rooms': [('Beach Villa', 350000, 2)]},
                    {'name': 'Mango Drift Lodge', 'type': 'lodge', 'price': 55000, 'desc': 'Beautiful beachfront budget lodge.', 'amenities': 'WiFi, Bar, Restaurant', 'rooms': [('Beach Chalet', 55000, 2)]}
                ],
                'activities': [
                    ('Snorkeling at Mbuna Rocks', 'See the colorful cichlid fish.', 20000, 2),
                    ('St Peters Cathedral Tour', 'Visit the historic Anglican cathedral.', 5000, 1)
                ],
                'restaurants': [
                    ('Kaya Mawa Restaurant', 'Gourmet International'),
                    ('Mango Drift Kitchen', 'Local & Western')
                ]
            },
            'Nkhata Bay': {
                'hostels': [
                    {'name': 'Mayoka Village', 'type': 'lodge', 'price': 40000, 'desc': 'Legendary lakeside lodge with a great vibe.', 'amenities': 'WiFi, Restaurant, Bar, Kayaks', 'rooms': [('Bungalow', 40000, 2), ('Camping', 10000, 1)]},
                    {'name': 'Njaya Lodge', 'type': 'lodge', 'price': 65000, 'desc': 'Quiet and peaceful lodge on the lake.', 'amenities': 'Restaurant, Bar', 'rooms': [('Standard Room', 65000, 2)]}
                ],
                'activities': [
                    ('Kayaking to Kande Beach', 'Paddle along the beautiful coast.', 15000, 4),
                    ('Scuba Diving', 'Explore the underwater world.', 45000, 3)
                ],
                'restaurants': [
                    ('Mayoka Restaurant', 'Fusion & Local'),
                    ('Njaya Restaurant', 'Malawian Cuisine')
                ]
            }
        }

        for dest_name, items in data.items():
            try:
                dest = Destination.objects.get(name=dest_name)
                
                # Add Hostels & Rooms
                for h in items.get('hostels', []):
                    hostel, _ = Hostel.objects.get_or_create(
                        destination=dest, name=h['name'],
                        defaults={'type': h['type'], 'price_per_night': h['price'], 'description': h['desc'], 'amenities': h['amenities']}
                    )
                    for r in h.get('rooms', []):
                        RoomType.objects.get_or_create(
                            hostel=hostel, name=r[0],
                            defaults={'price_per_night': r[1], 'capacity': r[2], 'quantity_available': 5}
                        )
                
                # Add Activities
                for a in items.get('activities', []):
                    Activity.objects.get_or_create(
                        destination=dest, name=a[0],
                        defaults={'description': a[1], 'price': a[2], 'duration_hours': a[3]}
                    )
                    
                # Add Restaurants
                for r in items.get('restaurants', []):
                    Restaurant.objects.get_or_create(
                        destination=dest, name=r[0],
                        defaults={'cuisine': r[1]}
                    )

            except Destination.DoesNotExist:
                self.stdout.write(self.style.WARNING(f"Destination not found: {dest_name}"))

        self.stdout.write(self.style.SUCCESS('Successfully added lodges, activities, and restaurants to Lake destinations!'))