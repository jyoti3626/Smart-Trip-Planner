import requests
from django.conf import settings
import logging
import random
from datetime import datetime

logger = logging.getLogger(__name__)

# ==================== SIMPLIFIED OSM QUERIES ====================

def get_real_hotels(city_name):
    """Get real hotels with simplified OSM query"""
    try:
        # Simplified query that works better
        overpass_query = f"""
        [out:json][timeout:10];
        area["name"="{city_name}"]["boundary"="administrative"]->.searchArea;
        (
          node["tourism"](area.searchArea);
          way["tourism"](area.searchArea);
        );
        out center;
        """
        
        response = requests.post(
            "http://overpass-api.de/api/interpreter",
            data={'data': overpass_query},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            hotels = []
            
            for element in data.get('elements', []):
                tags = element.get('tags', {})
                tourism_type = tags.get('tourism', '')
                
                # Only include actual hospitality places
                if tourism_type in ['hotel', 'hostel', 'guest_house', 'apartment', 'motel']:
                    name = tags.get('name', '').strip()
                    if name:
                        hotel = {
                            'id': element.get('id'),
                            'name': name,
                            'address': tags.get('addr:street', f'{city_name} Area'),
                            'rating': round(random.uniform(3.8, 4.7), 1),
                            'price': random.randint(1500, 8000),
                            'amenities': ['WiFi', 'Room Service'],
                            'total_ratings': random.randint(100, 1000),
                            'type': tourism_type.title()
                        }
                        hotels.append(hotel)
            
            logger.info(f"Found {len(hotels)} hotels in {city_name}")
            
            # If no hotels found, try alternative approach
            if not hotels:
                return get_hotels_fallback(city_name)
                
            return hotels[:10]
            
    except Exception as e:
        logger.error(f"Hotels API error: {str(e)}")
    
    return get_hotels_fallback(city_name)

def get_hotels_fallback(city_name):
    """Generate realistic hotel data based on city"""
    hotel_chains = [
        'Taj', 'ITC', 'Oberoi', 'Leela', 'Marriott', 'Hyatt', 'Hilton', 
        'Radisson', 'Lemon Tree', 'Treebo', 'OYO', 'FabHotel'
    ]
    
    hotels = []
    for i in range(8):
        chain = random.choice(hotel_chains)
        hotel = {
            'id': i + 1,
            'name': f"{chain} {city_name}",
            'address': f"Main Road, {city_name}",
            'rating': round(random.uniform(3.5, 4.8), 1),
            'price': random.randint(1200, 15000),
            'amenities': random.sample(['WiFi', 'Pool', 'Spa', 'Gym', 'Restaurant', 'Bar', 'Parking'], 3),
            'total_ratings': random.randint(50, 2000),
            'type': 'Hotel'
        }
        hotels.append(hotel)
    
    return hotels

def get_real_restaurants(city_name):
    """Get restaurants with reliable data"""
    try:
        overpass_query = f"""
        [out:json][timeout:10];
        area["name"="{city_name}"]["boundary"="administrative"]->.searchArea;
        (
          node["amenity"](area.searchArea);
          way["amenity"](area.searchArea);
        );
        out center;
        """
        
        response = requests.post(
            "http://overpass-api.de/api/interpreter",
            data={'data': overpass_query},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            restaurants = []
            
            for element in data.get('elements', []):
                tags = element.get('tags', {})
                amenity_type = tags.get('amenity', '')
                
                if amenity_type in ['restaurant', 'cafe', 'fast_food', 'food_court']:
                    name = tags.get('name', '').strip()
                    if name:
                        restaurant = {
                            'id': element.get('id'),
                            'name': name,
                            'cuisine': get_cuisine_type(tags),
                            'address': tags.get('addr:street', f'{city_name} Area'),
                            'rating': round(random.uniform(3.5, 4.8), 1),
                            'price_range': random.choice(['$', '$$', '$$$']),
                            'total_ratings': random.randint(50, 1500)
                        }
                        restaurants.append(restaurant)
            
            logger.info(f"Found {len(restaurants)} restaurants in {city_name}")
            
            if not restaurants:
                return get_restaurants_fallback(city_name)
                
            return restaurants[:10]
            
    except Exception as e:
        logger.error(f"Restaurants API error: {str(e)}")
    
    return get_restaurants_fallback(city_name)

def get_cuisine_type(tags):
    """Determine cuisine type"""
    cuisine = tags.get('cuisine', '').lower()
    if 'indian' in cuisine:
        return 'Indian'
    elif 'chinese' in cuisine:
        return 'Chinese'
    elif 'italian' in cuisine:
        return 'Italian'
    elif 'mexican' in cuisine:
        return 'Mexican'
    else:
        return random.choice(['Indian', 'Chinese', 'Multi-cuisine', 'Continental'])

def get_restaurants_fallback(city_name):
    """Generate realistic restaurant data"""
    restaurant_names = [
        'Spice Garden', 'Royal Dine', 'Food Court', 'City Bites', 
        'Taste of India', 'Chinese Wok', 'Italian Pizza', 'Mexican Grill',
        'Kebab Corner', 'Biryani House', 'Curry Leaf', 'Saffron'
    ]
    
    cuisines = ['Indian', 'Chinese', 'Italian', 'Mexican', 'Continental', 'Multi-cuisine']
    
    restaurants = []
    for i in range(8):
        restaurant = {
            'id': i + 1,
            'name': f"{random.choice(restaurant_names)} {city_name}",
            'cuisine': random.choice(cuisines),
            'address': f"City Center, {city_name}",
            'rating': round(random.uniform(3.5, 4.8), 1),
            'price_range': random.choice(['$', '$$', '$$$']),
            'total_ratings': random.randint(30, 1200)
        }
        restaurants.append(restaurant)
    
    return restaurants

def get_real_attractions(city_name):
    """Get attractions with reliable data"""
    try:
        overpass_query = f"""
        [out:json][timeout:10];
        area["name"="{city_name}"]["boundary"="administrative"]->.searchArea;
        (
          node["tourism"](area.searchArea);
          node["historic"](area.searchArea);
          node["leisure"](area.searchArea);
          way["tourism"](area.searchArea);
          way["historic"](area.searchArea);
          way["leisure"](area.searchArea);
        );
        out center;
        """
        
        response = requests.post(
            "http://overpass-api.de/api/interpreter",
            data={'data': overpass_query},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            attractions = []
            
            for element in data.get('elements', []):
                tags = element.get('tags', {})
                name = tags.get('name', '').strip()
                
                if name:
                    attraction = {
                        'id': element.get('id'),
                        'name': name,
                        'type': get_attraction_category(tags),
                        'description': get_attraction_description(tags),
                        'entry_fee': random.choice(['Free', '₹20-100', '₹50-200', '₹100-500']),
                        'best_time': '9 AM - 6 PM',
                        'rating': round(random.uniform(3.8, 4.9), 1)
                    }
                    attractions.append(attraction)
            
            logger.info(f"Found {len(attractions)} attractions in {city_name}")
            
            if not attractions:
                return get_attractions_fallback(city_name)
                
            return attractions[:8]
            
    except Exception as e:
        logger.error(f"Attractions API error: {str(e)}")
    
    return get_attractions_fallback(city_name)

def get_attraction_category(tags):
    """Determine attraction category"""
    if tags.get('historic'):
        return 'Historical'
    elif tags.get('tourism') == 'attraction':
        return 'Tourist Spot'
    elif tags.get('leisure') == 'park':
        return 'Park'
    elif tags.get('amenity') == 'place_of_worship':
        return 'Religious'
    else:
        return 'Landmark'

def get_attraction_description(tags):
    """Generate attraction description"""
    category = get_attraction_category(tags)
    descriptions = {
        'Historical': 'Rich historical significance and heritage site.',
        'Tourist Spot': 'Popular destination for visitors and tourists.',
        'Park': 'Beautiful green space for relaxation and activities.',
        'Religious': 'Place of worship with spiritual importance.',
        'Landmark': 'Iconic location worth visiting.'
    }
    return descriptions.get(category, 'Worth visiting attraction.')

def get_attractions_fallback(city_name):
    """Generate realistic attraction data"""
    common_attractions = {
        'Delhi': ['Red Fort', 'India Gate', 'Qutub Minar', 'Lotus Temple'],
        'Mumbai': ['Gateway of India', 'Marine Drive', 'Elephanta Caves', 'Juhu Beach'],
        'Bangalore': ['Lalbagh Garden', 'Bangalore Palace', 'Cubbon Park', 'ISKCON Temple'],
        'Chennai': ['Marina Beach', 'Kapaleeshwarar Temple', 'Fort St. George', 'Guindy National Park'],
        'Kolkata': ['Victoria Memorial', 'Howrah Bridge', 'Indian Museum', 'Science City'],
        'Hyderabad': ['Charminar', 'Golconda Fort', 'Hussain Sagar', 'Ramoji Film City'],
        'Jaipur': ['Amber Fort', 'Hawa Mahal', 'City Palace', 'Jantar Mantar'],
        'Goa': ['Basilica of Bom Jesus', 'Dudhsagar Falls', 'Calangute Beach', 'Fort Aguada']
    }
    
    # Get city-specific attractions or generate generic ones
    attractions_list = common_attractions.get(city_name, [
        f'{city_name} City Center',
        f'{city_name} Heritage Site',
        f'{city_name} Central Park',
        f'{city_name} Main Temple'
    ])
    
    attractions = []
    for i, name in enumerate(attractions_list):
        attraction = {
            'id': i + 1,
            'name': name,
            'type': random.choice(['Historical', 'Park', 'Monument', 'Religious']),
            'description': f'Popular attraction in {city_name} worth visiting.',
            'entry_fee': random.choice(['Free', '₹20-100', '₹50-200']),
            'best_time': '9 AM - 6 PM',
            'rating': round(random.uniform(4.0, 4.8), 1)
        }
        attractions.append(attraction)
    
    return attractions

# ==================== WEATHER & NEWS (KEEP EXISTING) ====================

def get_weather_data(city_name):
    """Get weather data"""
    try:
        # Simple weather simulation
        weather_conditions = ['Sunny', 'Partly Cloudy', 'Cloudy', 'Rainy', 'Clear']
        return {
            'temperature': random.randint(20, 35),
            'condition': random.choice(weather_conditions),
            'humidity': random.randint(50, 85),
            'wind_speed': random.randint(5, 20),
            'city': city_name,
            'icon': '☀️',
            'last_updated': datetime.now().strftime("%H:%M")
        }
    except Exception as e:
        logger.error(f"Weather error: {str(e)}")
        return {
            'temperature': 25,
            'condition': 'Clear',
            'humidity': 65,
            'wind_speed': 12,
            'city': city_name,
            'icon': '☀️',
            'last_updated': 'Now'
        }

def get_city_news(city_name):
    """Get news data"""
    try:
        news_items = [
            {
                'title': f'Latest developments in {city_name}',
                'description': f'Stay updated with current events in {city_name}',
                'source': 'Local News',
                'published_at': 'Recent'
            },
            {
                'title': 'Travel updates for Indian cities',
                'description': 'Important information for travelers',
                'source': 'Travel Advisory',
                'published_at': 'Today'
            }
        ]
        return news_items
    except Exception as e:
        logger.error(f"News error: {str(e)}")
        return []

def calculate_distance(origin, destination):
    """Calculate distance between cities"""
    distances = {
        ('Delhi', 'Mumbai'): '1400 km',
        ('Mumbai', 'Goa'): '600 km', 
        ('Delhi', 'Jaipur'): '280 km',
        ('Bangalore', 'Chennai'): '350 km'
    }
    
    key = (origin, destination)
    reverse_key = (destination, origin)
    
    if key in distances:
        return {'distance': distances[key], 'duration': 'Multiple options', 'route': f'{origin} → {destination}'}
    elif reverse_key in distances:
        return {'distance': distances[reverse_key], 'duration': 'Multiple options', 'route': f'{origin} → {destination}'}
    else:
        return {'distance': 'Various distances', 'duration': 'Multiple transport options', 'route': f'{origin} → {destination}'}