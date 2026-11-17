from django.core.management.base import BaseCommand
from destinations.models import Restaurant

class Command(BaseCommand):
    help = 'Adds sample menus to existing restaurants'

    def handle(self, *args, **kwargs):
        menus = {
            'riverside grill': 'Grilled Chambo (Lake Fish) - MWK 12,000\nBeef Nyama Choma - MWK 10,000\nNshima and Relish - MWK 5,000\nChips and Chicken - MWK 8,000\nLocal Sodas & Beers - MWK 2,000',
            'the dam spot': 'Nshima with Goat Meat - MWK 6,000\nRice and Beans - MWK 4,000\nFried Tilapia - MWK 9,000\nMandasi (Local Doughnuts) - MWK 1,500',
            'mvuu restaurant': 'Buffet Breakfast - MWK 15,000\nRoast Chicken - MWK 12,000\nVegetarian Curry - MWK 10,000\nFresh Fruit Platter - MWK 5,000',
            'ku chawe restaurant': 'Trout Fillet - MWK 18,000\nBeef Steak - MWK 20,000\nMalawian Tea & Scones - MWK 4,000\nTomato Soup - MWK 5,000',
            'chelinda restaurant': 'Nyika Highland Trout - MWK 22,000\nRoast Lamb - MWK 25,000\nMushroom Soup - MWK 6,000\nPineapple Fritters - MWK 5,000',
            'mayoka restaurant': 'Seafood Pizza - MWK 15,000\nChambo Fillets - MWK 12,000\nBeef Burger - MWK 10,000\nSmoothie Bowls - MWK 6,000',
        }

        count = 0
        # Loop through every restaurant in the database
        for r in Restaurant.objects.all():
            # Check if the restaurant name matches any key in our dictionary (case-insensitive)
            name_lower = r.name.lower().strip()
            if name_lower in menus:
                r.menu = menus[name_lower]
                r.save()
                count += 1
                self.stdout.write(self.style.SUCCESS(f'Updated menu for: {r.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'No menu found for: {r.name}'))

        self.stdout.write(self.style.SUCCESS(f'Successfully added menus to {count} restaurants!'))