from django.core.management.base import BaseCommand
from trip_planner.models import City

class Command(BaseCommand):
    help = 'Populate database with Indian cities'
    
    def handle(self, *args, **kwargs):
        indian_cities = [
            {
                'name': 'Delhi',
                'country': 'India',
                'description': 'The capital city of India, known for its rich history, vibrant culture, and bustling markets. Home to iconic landmarks like Red Fort and India Gate.',
                'popular_attractions': 'Red Fort, India Gate, Qutub Minar, Lotus Temple, Chandni Chowk, Akshardham Temple',
                'best_time_to_visit': 'October to March'
            },
            {
                'name': 'Mumbai',
                'country': 'India',
                'description': 'Financial capital of India, famous for Bollywood, Marine Drive, Gateway of India, and vibrant street food culture.',
                'popular_attractions': 'Gateway of India, Marine Drive, Juhu Beach, Elephanta Caves, Siddhivinayak Temple, Colaba Causeway',
                'best_time_to_visit': 'November to February'
            },
            {
                'name': 'Bangalore',
                'country': 'India',
                'description': 'Silicon Valley of India, known for its pleasant climate, IT industry, beautiful parks, and vibrant nightlife.',
                'popular_attractions': 'Lalbagh Botanical Garden, Bangalore Palace, Cubbon Park, ISKCON Temple, UB City, Bannerghatta National Park',
                'best_time_to_visit': 'Throughout the year'
            },
            {
                'name': 'Chennai',
                'country': 'India',
                'description': 'Cultural capital of South India, known for its temples, classical music, and beautiful Marina Beach.',
                'popular_attractions': 'Marina Beach, Kapaleeshwarar Temple, Government Museum, San Thome Basilica, MGR Film City, Covelong Beach',
                'best_time_to_visit': 'November to February'
            },
            {
                'name': 'Kolkata',
                'country': 'India',
                'description': 'City of Joy, known for its literary heritage, colonial architecture, and delicious Bengali cuisine.',
                'popular_attractions': 'Victoria Memorial, Howrah Bridge, Dakshineswar Kali Temple, Indian Museum, Science City, Princep Ghat',
                'best_time_to_visit': 'October to March'
            },
            {
                'name': 'Hyderabad',
                'country': 'India',
                'description': 'City of Pearls and Biryani, famous for its historic monuments, IT industry, and delicious cuisine.',
                'popular_attractions': 'Charminar, Golconda Fort, Ramoji Film City, Hussain Sagar Lake, Salar Jung Museum, Birla Mandir',
                'best_time_to_visit': 'October to March'
            },
            {
                'name': 'Jaipur',
                'country': 'India',
                'description': 'Pink City of India, part of the Golden Triangle, known for its magnificent forts, palaces, and vibrant markets.',
                'popular_attractions': 'Amber Fort, Hawa Mahal, City Palace, Jantar Mantar, Jal Mahal, Nahargarh Fort, Birla Temple',
                'best_time_to_visit': 'October to March'
            },
            {
                'name': 'Goa',
                'country': 'India',
                'description': 'Beach paradise known for its beautiful coastline, Portuguese heritage, vibrant nightlife, and seafood.',
                'popular_attractions': 'Calangute Beach, Baga Beach, Fort Aguada, Basilica of Bom Jesus, Anjuna Flea Market, Dudhsagar Falls',
                'best_time_to_visit': 'November to February'
            },
            {
                'name': 'Kerala',
                'country': 'India',
                'description': 'Gods Own Country, famous for backwaters, Ayurvedic treatments, lush greenery, and houseboat stays.',
                'popular_attractions': 'Alleppey Backwaters, Munnar Hill Station, Fort Kochi, Kovalam Beach, Periyar Wildlife Sanctuary, Athirapally Falls',
                'best_time_to_visit': 'September to March'
            },
            {
                'name': 'Agra',
                'country': 'India',
                'description': 'Home to the iconic Taj Mahal, a city with rich Mughal heritage and architectural marvels.',
                'popular_attractions': 'Taj Mahal, Agra Fort, Fatehpur Sikri, Itmad-ud-Daulah Tomb, Mehtab Bagh, Jama Masjid',
                'best_time_to_visit': 'October to March'
            },
            {
                'name': 'Varanasi',
                'country': 'India',
                'description': 'Spiritual capital of India, one of the oldest living cities in the world, known for ghats and Ganga Aarti.',
                'popular_attractions': 'Dashashwamedh Ghat, Kashi Vishwanath Temple, Sarnath, Manikarnika Ghat, Ramnagar Fort, Ganga Aarti',
                'best_time_to_visit': 'October to March'
            },
            {
                'name': 'Udaipur',
                'country': 'India',
                'description': 'City of Lakes, known for its romantic setting, beautiful palaces, and lakeside hotels.',
                'popular_attractions': 'City Palace, Lake Pichola, Jag Mandir, Saheliyon Ki Bari, Fateh Sagar Lake, Monsoon Palace',
                'best_time_to_visit': 'September to March'
            }
        ]
        
        for city_data in indian_cities:
            city, created = City.objects.get_or_create(
                name=city_data['name'],
                country=city_data['country'],
                defaults=city_data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Successfully created {city.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'{city.name} already exists')
                )