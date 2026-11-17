from django.core.management.base import BaseCommand
from destinations.models import Destination, Hostel, RoomType, Activity, Restaurant

class Command(BaseCommand):
    help = 'Seeds all remaining destinations with lodges, rooms, activities, and restaurants'

    def handle(self, *args, **kwargs):
        data = {
            'Kapichira Dam': {
                'hostels': [
                    {'name': 'Shire River Lodge', 'type': 'lodge', 'price': 45000, 'desc': 'Comfortable lodge near the dam.', 'rooms': [('Standard Room', 45000, 2)]}
                ],
                'activities': [
                    ('Dam Tour & Fishing', 'Enjoy fishing and guided tours of the dam.', 15000, 2),
                    ('Shire River Sunset Cruise', 'Beautiful sunset views on the river.', 25000, 2)
                ],
                'restaurants': [('Riverside Grill', 'Local & Grilled')]
            },
            'Kamuzu Dam': {
                'hostels': [
                    {'name': 'Kamuzu View Guesthouse', 'type': 'guesthouse', 'price': 35000, 'desc': 'Close to the dam with a scenic view.', 'rooms': [('Double Room', 35000, 2)]}
                ],
                'activities': [('Picnic & Birdwatching', 'Relax by the water and spot local birds.', 5000, 3)],
                'restaurants': [('The Dam Spot', 'Malawian Cuisine')]
            },
            'Zomba Plateau': {
                'hostels': [
                    {'name': 'Ku Chawe Inn', 'type': 'hotel', 'price': 95000, 'desc': 'Historic hotel on the edge of the plateau.', 'rooms': [('Standard', 95000, 2), ('Suite', 150000, 4)]}
                ],
                'activities': [('Trout Fishing', 'Fish in the plateau streams.', 10000, 2), ('Horse Riding', 'Explore the plateau on horseback.', 20000, 1)],
                'restaurants': [('Ku Chawe Restaurant', 'Fine Dining')]
            },
            'Majete Wildlife Reserve': {
                'hostels': [
                    {'name': 'Mwembezi Lodge', 'type': 'lodge', 'price': 120000, 'desc': 'Luxury chalets overlooking the river.', 'rooms': [('Chalet', 120000, 2)]}
                ],
                'activities': [('Big Five Game Drive', 'Spot lions, elephants, and rhinos.', 45000, 4)],
                'restaurants': [('Mwembezi Dining', 'Gourmet')]
            },
            'Likoma Island': {
                'hostels': [
                    {'name': 'Kaya Mawa', 'type': 'lodge', 'price': 350000, 'desc': 'World-famous luxury lodge on the beach.', 'rooms': [('Beach Villa', 350000, 2)]}
                ],
                'activities': [('Snorkeling & Diving', 'Explore the clear waters.', 30000, 3)],
                'restaurants': [('Kaya Mawa Restaurant', 'International')]
            },
            'Nkhata Bay': {
                'hostels': [
                    {'name': 'Mayoka Village', 'type': 'lodge', 'price': 40000, 'desc': 'Famous backpacker and lodge spot.', 'rooms': [('Bungalow', 40000, 2)]}
                ],
                'activities': [('Kayaking', 'Paddle along the coast.', 15000, 2)],
                'restaurants': [('Mayoka Restaurant', 'Fusion')]
            },
            'Mumbo Island': {
                'hostels': [
                    {'name': 'Mumbo Island Camp', 'type': 'camp', 'price': 180000, 'desc': 'Eco-friendly tented camp.', 'rooms': [('Safari Tent', 180000, 2)]}
                ],
                'activities': [('Scuba Diving', 'Explore the cichlid fish.', 40000, 2)],
                'restaurants': [('Island Dining', 'Seafood')]
            },
            'Nyika National Park': {
                'hostels': [
                    {'name': 'Chelinda Lodge', 'type': 'lodge', 'price': 150000, 'desc': 'High-altitude luxury.', 'rooms': [('Log Cabin', 150000, 4)]}
                ],
                'activities': [('Mountain Biking', 'Cycle the grasslands.', 25000, 3)],
                'restaurants': [('Chelinda Restaurant', 'International')]
            },
            'Kasungu National Park': {
                'hostels': [
                    {'name': 'Lifupa Lodge', 'type': 'lodge', 'price': 50000, 'desc': 'Basic but comfortable safari lodge.', 'rooms': [('Standard', 50000, 2)]}
                ],
                'activities': [('Walking Safari', 'Guided walk through the bush.', 15000, 3)],
                'restaurants': [('Lifupa Restaurant', 'Local')]
            },
            'Nkhotakota Wildlife Reserve': {
                'hostels': [
                    {'name': 'Tongole Wilderness Lodge', 'type': 'lodge', 'price': 200000, 'desc': 'Eco-luxury in the miombo woodland.', 'rooms': [('River Suite', 200000, 2)]}
                ],
                'activities': [('Canoe Safari', 'Paddle down the Bua River.', 35000, 3)],
                'restaurants': [('Tongole Restaurant', 'Gourmet')]
            },
            'Lake Chilwa': {
                'hostels': [
                    {'name': 'Chilwa Birders Camp', 'type': 'camp', 'price': 30000, 'desc': 'Simple camp for birdwatchers.', 'rooms': [('Tent', 30000, 2)]}
                ],
                'activities': [('Birdwatching Tour', 'See hundreds of bird species.', 10000, 4)],
                'restaurants': [('Local Fish Grill', 'Seafood')]
            },
            'Viphya Plateau': {
                'hostels': [
                    {'name': 'Luwawa Forest Lodge', 'type': 'lodge', 'price': 60000, 'desc': 'Forest lodge on the plateau.', 'rooms': [('Forest Cabin', 60000, 2)]}
                ],
                'activities': [('Forest Hiking', 'Walk through the pine forests.', 10000, 2)],
                'restaurants': [('Luwawa Restaurant', 'Local')]
            },
            'Shire River': {
                'hostels': [
                    {'name': 'Shire Camp', 'type': 'camp', 'price': 55000, 'desc': 'Tented camp near the river.', 'rooms': [('Tent', 55000, 2)]}
                ],
                'activities': [('Hippo & Croc Boat Safari', 'Get close to the wildlife.', 30000, 2)],
                'restaurants': [('River Camp Kitchen', 'Local')]
            },
            "William's Falls": {
                'hostels': [
                    {'name': 'Zomba Forest Lodge', 'type': 'lodge', 'price': 70000, 'desc': 'Cozy lodge surrounded by nature.', 'rooms': [('Double', 70000, 2)]}
                ],
                'activities': [('Waterfall Hike', 'Trek to the base of the falls.', 8000, 2)],
                'restaurants': [('Forest Cafe', 'Snacks & Coffee')]
            },
            'Dedza Pottery & Chongoni Rock Art': {
                'hostels': [
                    {'name': 'Dedza Pottery Lodge', 'type': 'lodge', 'price': 45000, 'desc': 'Stay at the famous pottery.', 'rooms': [('Standard', 45000, 2)]}
                ],
                'activities': [('Pottery Making Class', 'Learn to make pottery.', 12000, 2), ('Rock Art Tour', 'See ancient rock paintings.', 5000, 2)],
                'restaurants': [('Dedza Pottery Cafe', 'Cafe')]
            }
        }

        for dest_name, items in data.items():
            try:
                dest = Destination.objects.get(name=dest_name)
                
                # Add Hostels & Rooms
                for h in items.get('hostels', []):
                    hostel, _ = Hostel.objects.get_or_create(
                        destination=dest, name=h['name'],
                        defaults={'type': h['type'], 'price_per_night': h['price'], 'description': h['desc'], 'amenities': 'WiFi, Restaurant, Parking'}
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
                pass

        self.stdout.write(self.style.SUCCESS('Successfully added data to all destinations!'))