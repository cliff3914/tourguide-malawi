from django.core.management.base import BaseCommand
from destinations.models import Destination, Activity, Restaurant

class Command(BaseCommand):
    help = 'Adds sample activities and restaurants to destinations'

    def handle(self, *args, **kwargs):
        # Dictionary mapping Destination Name to their Activities and Restaurants
        data = {
            'Liwonde National Park': {
                'activities': [
                    ('Boat Safari on Shire River', 'See hippos, crocs, and elephants from the water.', 45000, 3),
                    ('Guided Game Drive', 'Morning or afternoon drive with a park ranger.', 35000, 3),
                ],
                'restaurants': [
                    ('Mvuu Restaurant', 'Malawian & International'),
                    ('Chintheche Inn Restaurant', 'Seafood & Local Cuisine'),
                ]
            },
            'Lake Malawi (Cape Maclear)': {
                'activities': [
                    ('Kayaking & Snorkeling', 'Explore the crystal clear waters and cichlid fish.', 15000, 2),
                    ('Sunset Boat Cruise', 'Relaxing boat ride on the lake.', 25000, 2),
                ],
                'restaurants': [
                    ('The Funky Cichlid', 'Bar & Grill'),
                    ('Fat Monkeys', 'Pizza & Local Dishes'),
                ]
            },
            'Mount Mulanje': {
                'activities': [
                    ('Sapitwa Peak Hike', 'Challenging multi-day hike to the highest peak.', 50000, 48),
                    ('Tea Plantation Tour', 'Walk through the vast tea estates at the foot of the mountain.', 10000, 2),
                ],
                'restaurants': [
                    ('Mulanje Boma Lodge Restaurant', 'Local Malawian'),
                ]
            },
            'Nyika National Park': {
                'activities': [
                    ('Mountain Biking Safari', 'Cycle through the rolling grasslands.', 40000, 4),
                    ('Birdwatching Walk', 'Spot the endemic Denham\'s Bustard and other species.', 20000, 3),
                ],
                'restaurants': [
                    ('Chelinda Lodge Restaurant', 'Fine Dining'),
                ]
            }
        }

        act_count = 0
        rest_count = 0

        for dest_name, items in data.items():
            try:
                dest = Destination.objects.get(name=dest_name)
                
                # Add Activities
                for act_name, act_desc, act_price, act_hours in items['activities']:
                    Activity.objects.get_or_create(
                        destination=dest,
                        name=act_name,
                        defaults={'description': act_desc, 'price': act_price, 'duration_hours': act_hours}
                    )
                    act_count += 1
                
                # Add Restaurants
                for rest_name, rest_cuisine in items['restaurants']:
                    Restaurant.objects.get_or_create(
                        destination=dest,
                        name=rest_name,
                        defaults={'cuisine': rest_cuisine}
                    )
                    rest_count += 1

            except Destination.DoesNotExist:
                self.stdout.write(self.style.WARNING(f"Destination not found: {dest_name}"))

        self.stdout.write(self.style.SUCCESS(f'Added {act_count} activities and {rest_count} restaurants!'))