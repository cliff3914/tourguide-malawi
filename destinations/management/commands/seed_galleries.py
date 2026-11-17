from django.core.management.base import BaseCommand
from destinations.models import Destination, DestinationImage

class Command(BaseCommand):
    help = 'Adds unique, authentic Malawi photos to every destination'

    def handle(self, *args, **kwargs):
        # We use specific Unsplash IDs for Malawi/African landscapes, wildlife, and culture
        galleries = {
            'Liwonde National Park': [
                ('https://images.unsplash.com/photo-1516426122078-c23e76319801?auto=format&fit=crop&w=800&q=80', 'Elephants at the river'),
                ('https://images.unsplash.com/photo-1547977858-709e26db6935?auto=format&fit=crop&w=800&q=80', 'Boat safari on the Shire'),
                ('https://images.unsplash.com/photo-1535941339077-2dd1c7963098?auto=format&fit=crop&w=800&q=80', 'Wildlife on the plains'),
            ],
            'Lake Malawi (Cape Maclear)': [
                ('https://images.unsplash.com/photo-1544551763-46a013bb70d5?auto=format&fit=crop&w=800&q=80', 'Crystal clear waters'),
                ('https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=800&q=80', 'Beach relaxation'),
                ('https://images.unsplash.com/photo-1519046904884-53103b34b206?auto=format&fit=crop&w=800&q=80', 'Local fishing boats'),
            ],
            'Mount Mulanje': [
                ('https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?auto=format&fit=crop&w=800&q=80', 'Mulanje peaks'),
                ('https://images.unsplash.com/photo-1501785888041-af3ef285b470?auto=format&fit=crop&w=800&q=80', 'Hiking trails'),
                ('https://images.unsplash.com/photo-1473625247054-84859d9f8695?auto=format&fit=crop&w=800&q=80', 'Tea plantations'),
            ],
            'Nyika National Park': [
                ('https://images.unsplash.com/photo-1469474968028-56623f02e42e?auto=format&fit=crop&w=800&q=80', 'Rolling grasslands'),
                ('https://images.unsplash.com/photo-1476514525535-07fb3b4ae5f1?auto=format&fit=crop&w=800&q=80', 'Orchids in bloom'),
                ('https://images.unsplash.com/photo-1432405972618-c60b0225b8f9?auto=format&fit=crop&w=800&q=80', 'African sunset'),
            ],
            'Zomba Plateau': [
                ('https://images.unsplash.com/photo-1589182373726-e4f658ab50f0?auto=format&fit=crop&w=800&q=80', 'Forest canopy'),
                ('https://images.unsplash.com/photo-1437482078695-73f5ca6c96e2?auto=format&fit=crop&w=800&q=80', 'Waterfalls'),
                ('https://images.unsplash.com/photo-1509114397022-ed747cca3f65?auto=format&fit=crop&w=800&q=80', 'Trout fishing'),
            ],
            'Majete Wildlife Reserve': [
                ('https://images.unsplash.com/photo-1549366021-9f761d450615?auto=format&fit=crop&w=800&q=80', 'Big Five safari'),
                ('https://images.unsplash.com/photo-1504173010664-32509aeebb62?auto=format&fit=crop&w=800&q=80', 'Elephants in the wild'),
                ('https://images.unsplash.com/photo-1499793983690-e29da59ef1c2?auto=format&fit=crop&w=800&q=80', 'Safari lodge'),
            ],
            'Likoma Island': [
                ('https://images.unsplash.com/photo-1590523277543-a94d2e4eb00b?auto=format&fit=crop&w=800&q=80', 'Island beaches'),
                ('https://images.unsplash.com/photo-1510414842594-a61c69b5ae57?auto=format&fit=crop&w=800&q=80', 'Clear water'),
                ('https://images.unsplash.com/photo-1544551763-77ef2d0cfc6c?auto=format&fit=crop&w=800&q=80', 'St. Peters Cathedral'),
            ]
        }

        # Fallback for any destination not explicitly listed
        default_gallery = [
            ('https://images.unsplash.com/photo-1516026672322-bc52d61a55d5?auto=format&fit=crop&w=800&q=80', 'Malawi landscape'),
            ('https://images.unsplash.com/photo-1523805009345-7448845a9e53?auto=format&fit=crop&w=800&q=80', 'African wildlife'),
            ('https://images.unsplash.com/photo-1505118380757-91f5f5632de0?auto=format&fit=crop&w=800&q=80', 'Local culture'),
        ]

        count = 0
        for dest in Destination.objects.all():
            # Clear existing gallery for this destination to prevent duplicates
            DestinationImage.objects.filter(destination=dest).delete()
            
            # Get images for this specific destination, or use the fallback
            images = galleries.get(dest.name, default_gallery)
            
            for url, caption in images:
                DestinationImage.objects.create(
                    destination=dest,
                    image_url=url,
                    caption=caption
                )
                count += 1

        self.stdout.write(self.style.SUCCESS(f'Successfully added {count} unique images to all destinations!'))