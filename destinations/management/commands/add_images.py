from django.core.management.base import BaseCommand
from destinations.models import Destination

class Command(BaseCommand):
    help = 'Adds beautiful Unsplash images to the seeded destinations'

    def handle(self, *args, **kwargs):
        # Dictionary mapping destination names to image URLs
        image_data = {
            'Liwonde National Park': 'https://images.unsplash.com/photo-1516426122078-c23e76319801?auto=format&fit=crop&w=800&q=80',
            'Nyika National Park': 'https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?auto=format&fit=crop&w=800&q=80',
            'Majete Wildlife Reserve': 'https://images.unsplash.com/photo-1547977858-709e26db6935?auto=format&fit=crop&w=800&q=80',
            'Kasungu National Park': 'https://images.unsplash.com/photo-1535941339077-2dd1c7963098?auto=format&fit=crop&w=800&q=80',
            'Nkhotakota Wildlife Reserve': 'https://images.unsplash.com/photo-1504173010664-32509aeebb62?auto=format&fit=crop&w=800&q=80',
            
            'Lake Malawi (Cape Maclear)': 'https://images.unsplash.com/photo-1544551763-46a013bb70d5?auto=format&fit=crop&w=800&q=80',
            'Nkhata Bay': 'https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=800&q=80',
            'Lake Chilwa': 'https://images.unsplash.com/photo-1476514525535-07fb3b4ae5f1?auto=format&fit=crop&w=800&q=80',
            
            'Likoma Island': 'https://images.unsplash.com/photo-1519046904884-53103b34b206?auto=format&fit=crop&w=800&q=80',
            'Mumbo Island': 'https://images.unsplash.com/photo-1499793983690-e29da59ef1c2?auto=format&fit=crop&w=800&q=80',
            
            'Mount Mulanje': 'https://images.unsplash.com/photo-1589182373726-e4f658ab50f0?auto=format&fit=crop&w=800&q=80',
            'Zomba Plateau': 'https://images.unsplash.com/photo-1473625247054-84859d9f8695?auto=format&fit=crop&w=800&q=80',
            'Viphya Plateau': 'https://images.unsplash.com/photo-1469474968028-56623f02e42e?auto=format&fit=crop&w=800&q=80',
            
            'Shire River': 'https://images.unsplash.com/photo-1437482078695-73f5ca6c96e2?auto=format&fit=crop&w=800&q=80',
            'Kapichira Dam': 'https://images.unsplash.com/photo-1509114397022-ed747cca3f65?auto=format&fit=crop&w=800&q=80',
            'Kamuzu Dam': 'https://images.unsplash.com/photo-1501785888041-af3ef285b470?auto=format&fit=crop&w=800&q=80',
            "William's Falls": 'https://images.unsplash.com/photo-1432405972618-c60b0225b8f9?auto=format&fit=crop&w=800&q=80',
            
            'Dedza Pottery & Chongoni Rock Art': 'https://images.unsplash.com/photo-1513364776144-60967b0f800f?auto=format&fit=crop&w=800&q=80',
        }

        updated_count = 0
        for name, url in image_data.items():
            try:
                dest = Destination.objects.get(name=name)
                dest.image_url = url
                dest.save()
                updated_count += 1
            except Destination.DoesNotExist:
                self.stdout.write(self.style.WARNING(f"Destination not found: {name}"))

        self.stdout.write(self.style.SUCCESS(f'Successfully added images to {updated_count} destinations!'))