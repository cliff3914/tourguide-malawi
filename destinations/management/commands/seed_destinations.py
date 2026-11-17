from django.core.management.base import BaseCommand
from django.utils.text import slugify
from destinations.models import Destination

class Command(BaseCommand):
    help = 'Seeds the database with real Malawian tourist destinations'

    def handle(self, *args, **kwargs):
        destinations_data = [
            # --- NATIONAL PARKS & RESERVES ---
            {
                'name': 'Liwonde National Park', 'region': 'Southern', 'location_type': 'park',
                'description': "Malawi's premier wildlife destination. Home to elephants, hippos, crocodiles, and antelope. Enjoy boat safaris on the Shire River and guided game drives.",
                'latitude': -14.8500, 'longitude': 35.3000, 'entry_fee': 30.00, 'opening_hours': '6:00 AM – 6:00 PM', 'best_time_to_visit': 'May to October',
                'wildlife': 5, 'lake_beach': 1, 'mountains': 1, 'culture': 1, 'adventure': 4, 'budget': 'mid'
            },
            {
                'name': 'Nyika National Park', 'region': 'Northern', 'location_type': 'park',
                'description': "The largest park in Malawi. Famous for its rolling grasslands, orchids, and large populations of zebra and roan antelope. Excellent for mountain biking and hiking.",
                'latitude': -10.6000, 'longitude': 33.7500, 'entry_fee': 25.00, 'opening_hours': '6:00 AM – 6:00 PM', 'best_time_to_visit': 'May to November',
                'wildlife': 4, 'lake_beach': 1, 'mountains': 4, 'culture': 2, 'adventure': 5, 'budget': 'mid'
            },
            {
                'name': 'Majete Wildlife Reserve', 'region': 'Southern', 'location_type': 'park',
                'description': "A massive conservation success story. Majete is now home to the Big Five (lion, leopard, rhino, elephant, and buffalo).",
                'latitude': -15.9500, 'longitude': 34.7500, 'entry_fee': 35.00, 'opening_hours': '6:00 AM – 6:00 PM', 'best_time_to_visit': 'May to October',
                'wildlife': 5, 'lake_beach': 1, 'mountains': 2, 'culture': 1, 'adventure': 4, 'budget': 'high'
            },
            {
                'name': 'Kasungu National Park', 'region': 'Central', 'location_type': 'park',
                'description': "Malawi's second-largest park, featuring miombo woodland and abundant birdlife. Great for walking safaris.",
                'latitude': -13.0000, 'longitude': 33.4000, 'entry_fee': 20.00, 'opening_hours': '6:00 AM – 6:00 PM', 'best_time_to_visit': 'May to October',
                'wildlife': 4, 'lake_beach': 1, 'mountains': 2, 'culture': 1, 'adventure': 3, 'budget': 'low'
            },
            {
                'name': 'Nkhotakota Wildlife Reserve', 'region': 'Central', 'location_type': 'park',
                'description': "Malawi's oldest and largest reserve, recently restocked with hundreds of elephants. Rugged terrain and the historic slave trade route.",
                'latitude': -12.8000, 'longitude': 34.0000, 'entry_fee': 20.00, 'opening_hours': '6:00 AM – 6:00 PM', 'best_time_to_visit': 'May to October',
                'wildlife': 4, 'lake_beach': 2, 'mountains': 3, 'culture': 1, 'adventure': 4, 'budget': 'mid'
            },
            
            # --- LAKES & BEACHES ---
            {
                'name': 'Lake Malawi (Cape Maclear)', 'region': 'Southern', 'location_type': 'lake',
                'description': "Crystal-clear waters, white sandy beaches, and relaxed beach lodges. Perfect for snorkeling, kayaking, and sailing. A UNESCO World Heritage site.",
                'latitude': -14.0167, 'longitude': 34.8500, 'entry_fee': 0.00, 'opening_hours': 'Open 24/7', 'best_time_to_visit': 'Year-round',
                'wildlife': 2, 'lake_beach': 5, 'mountains': 1, 'culture': 2, 'adventure': 3, 'budget': 'mid'
            },
            {
                'name': 'Nkhata Bay', 'region': 'Northern', 'location_type': 'lake',
                'description': "A lively lakeside village with a mix of diving, kayaking, and local culture. Famous for its chilled-out vibe and fresh chambo fish.",
                'latitude': -11.6000, 'longitude': 34.3000, 'entry_fee': 0.00, 'opening_hours': 'Open 24/7', 'best_time_to_visit': 'Year-round',
                'wildlife': 1, 'lake_beach': 5, 'mountains': 2, 'culture': 3, 'adventure': 3, 'budget': 'low'
            },
            {
                'name': 'Lake Chilwa', 'region': 'Southern', 'location_type': 'lake',
                'description': "A Ramsar wetland site and birdwatcher's paradise. The lake is known for its seasonal fluctuations and huge populations of water birds.",
                'latitude': -15.3000, 'longitude': 35.7000, 'entry_fee': 0.00, 'opening_hours': 'Daylight hours', 'best_time_to_visit': 'May to August',
                'wildlife': 3, 'lake_beach': 3, 'mountains': 1, 'culture': 2, 'adventure': 2, 'budget': 'low'
            },

            # --- ISLANDS ---
            {
                'name': 'Likoma Island', 'region': 'Northern', 'location_type': 'island',
                'description': "A secluded island with pristine beaches and the historic St. Peter's Cathedral. Perfect for a quiet, romantic getaway.",
                'latitude': -12.0667, 'longitude': 34.7333, 'entry_fee': 0.00, 'opening_hours': 'Open 24/7', 'best_time_to_visit': 'Year-round',
                'wildlife': 1, 'lake_beach': 5, 'mountains': 1, 'culture': 4, 'adventure': 2, 'budget': 'mid'
            },
            {
                'name': 'Mumbo Island', 'region': 'Southern', 'location_type': 'island',
                'description': "An eco-friendly island camp in Lake Malawi National Park. The ultimate spot for kayaking, snorkeling, and off-grid relaxation.",
                'latitude': -14.0667, 'longitude': 34.7833, 'entry_fee': 0.00, 'opening_hours': 'Open 24/7', 'best_time_to_visit': 'Year-round',
                'wildlife': 1, 'lake_beach': 5, 'mountains': 1, 'culture': 2, 'adventure': 3, 'budget': 'high'
            },

            # --- MOUNTAINS & PLATEAUS ---
            {
                'name': 'Mount Mulanje', 'region': 'Southern', 'location_type': 'mountain',
                'description': "The highest mountain in Central Africa. A hiker's paradise with dramatic granite peaks (like Sapitwa Peak), cedar forests, and vast tea plantations on its slopes.",
                'latitude': -15.9500, 'longitude': 35.6000, 'entry_fee': 15.00, 'opening_hours': '6:00 AM – 6:00 PM', 'best_time_to_visit': 'May to October',
                'wildlife': 1, 'lake_beach': 1, 'mountains': 5, 'culture': 2, 'adventure': 5, 'budget': 'low'
            },
            {
                'name': 'Zomba Plateau', 'region': 'Southern', 'location_type': 'mountain',
                'description': "A lush plateau offering forest walks, waterfalls, trout fishing, and panoramic views from Emperor's View.",
                'latitude': -15.3833, 'longitude': 35.3167, 'entry_fee': 10.00, 'opening_hours': '6:00 AM – 6:00 PM', 'best_time_to_visit': 'May to November',
                'wildlife': 2, 'lake_beach': 2, 'mountains': 4, 'culture': 3, 'adventure': 4, 'budget': 'low'
            },
            {
                'name': 'Viphya Plateau', 'region': 'Northern', 'location_type': 'mountain',
                'description': "Home to the Luwawa Dam and the famous Kawandama Mountain. Features indigenous forests and great cycling routes.",
                'latitude': -12.0000, 'longitude': 33.8000, 'entry_fee': 0.00, 'opening_hours': 'Open 24/7', 'best_time_to_visit': 'May to October',
                'wildlife': 2, 'lake_beach': 2, 'mountains': 4, 'culture': 1, 'adventure': 4, 'budget': 'mid'
            },

            # --- RIVERS, WATERFALLS & DAMS ---
            {
                'name': 'Shire River', 'region': 'Southern', 'location_type': 'river',
                'description': "Malawi's largest river, draining Lake Malawi. Famous for boat safaris, massive hippo pods, crocodiles, and incredible birdlife.",
                'latitude': -14.9500, 'longitude': 34.9000, 'entry_fee': 0.00, 'opening_hours': 'Daylight hours', 'best_time_to_visit': 'May to October',
                'wildlife': 4, 'lake_beach': 3, 'mountains': 1, 'culture': 1, 'adventure': 3, 'budget': 'mid'
            },
            {
                'name': 'Kapichira Dam', 'region': 'Southern', 'location_type': 'dam',
                'description': "A major hydroelectric dam on the Shire River. A great spot for fishing, birdwatching, and scenic drives.",
                'latitude': -15.5000, 'longitude': 34.7500, 'entry_fee': 5.00, 'opening_hours': '8:00 AM – 5:00 PM', 'best_time_to_visit': 'June to August',
                'wildlife': 2, 'lake_beach': 2, 'mountains': 2, 'culture': 1, 'adventure': 2, 'budget': 'low'
            },
            {
                'name': 'Kamuzu Dam', 'region': 'Central', 'location_type': 'dam',
                'description': "A scenic picnic spot just outside Lilongwe. Features a viewpoint, small entry fee, and a tranquil environment for a day trip.",
                'latitude': -14.0333, 'longitude': 33.7333, 'entry_fee': 3.00, 'opening_hours': '8:00 AM – 6:00 PM', 'best_time_to_visit': 'Year-round',
                'wildlife': 1, 'lake_beach': 2, 'mountains': 1, 'culture': 1, 'adventure': 1, 'budget': 'low'
            },
            {
                'name': "William's Falls", 'region': 'Southern', 'location_type': 'river',
                'description': "A stunning waterfall located on the Zomba Plateau. A short hike through the forest leads to this spectacular photo spot.",
                'latitude': -15.3667, 'longitude': 35.3333, 'entry_fee': 5.00, 'opening_hours': '6:00 AM – 6:00 PM', 'best_time_to_visit': 'Rainy season (Dec–Apr)',
                'wildlife': 1, 'lake_beach': 1, 'mountains': 3, 'culture': 1, 'adventure': 3, 'budget': 'low'
            },

            # --- CULTURAL SITES ---
            {
                'name': 'Dedza Pottery & Chongoni Rock Art', 'region': 'Central', 'location_type': 'cultural',
                'description': "A UNESCO World Heritage site featuring ancient rock art. Visit the nearby Dedza Pottery for workshops, craft markets, and great coffee.",
                'latitude': -14.3667, 'longitude': 34.3333, 'entry_fee': 10.00, 'opening_hours': '8:00 AM – 5:00 PM', 'best_time_to_visit': 'May to October',
                'wildlife': 1, 'lake_beach': 1, 'mountains': 2, 'culture': 5, 'adventure': 2, 'budget': 'low'
            },
        ]

        created_count = 0
        updated_count = 0

        for data in destinations_data:
            slug = slugify(data['name'])
            
            # update_or_create ensures we don't get duplicate errors if we run it twice
            obj, created = Destination.objects.update_or_create(
                name=data['name'],
                defaults={
                    'slug': slug,
                    'region': data['region'],
                    'location_type': data['location_type'],
                    'description': data['description'],
                    'latitude': data['latitude'],
                    'longitude': data['longitude'],
                    'entry_fee': data['entry_fee'],
                    'opening_hours': data['opening_hours'],
                    'best_time_to_visit': data['best_time_to_visit'],
                    'wildlife': data['wildlife'],
                    'lake_beach': data['lake_beach'],
                    'mountains': data['mountains'],
                    'culture': data['culture'],
                    'adventure': data['adventure'],
                    'budget': data['budget'],
                }
            )
            if created:
                created_count += 1
            else:
                updated_count += 1

        self.stdout.write(self.style.SUCCESS(
            f'Successfully loaded destinations! Created: {created_count}, Updated: {updated_count}'
        ))