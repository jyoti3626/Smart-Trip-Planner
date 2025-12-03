from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from my_smart_trip.session_manager import TripSessionManager
from trip_planner.models import SavedHotel, SavedRestaurant, Trip
from trip_planner.utils import get_real_hotels, get_real_restaurants  # Updated imports

@login_required
def find_hotels(request):
    trip_data = TripSessionManager.get_trip_data(request)
    
    if not trip_data:
        return redirect('plan_trip')
    
    destination = trip_data['destination']
    
    # Get REAL hotels data only
    real_hotels = get_real_hotels(destination)
    
    context = {
        'trip_data': trip_data,
        'hotels': real_hotels,
        'is_real_data': len(real_hotels) > 0
    }
    
    return render(request, 'accommodations/hotels.html', context)

@login_required
def find_restaurants(request):
    trip_data = TripSessionManager.get_trip_data(request)
    
    if not trip_data:
        return redirect('plan_trip')
    
    destination = trip_data['destination']
    
    # Get REAL restaurants data only
    real_restaurants = get_real_restaurants(destination)
    
    context = {
        'trip_data': trip_data,
        'restaurants': real_restaurants,
        'is_real_data': len(real_restaurants) > 0
    }
    
    return render(request, 'accommodations/restaurants.html', context)

@login_required
def save_hotel(request):
    if request.method == 'POST':
        try:
            hotel_id = request.POST.get('hotel_id')
            hotel_name = request.POST.get('name')
            hotel_address = request.POST.get('address')
            hotel_price = request.POST.get('price')
            hotel_rating = request.POST.get('rating')
            
            # Get current trip data from session
            trip_data = TripSessionManager.get_trip_data(request)
            
            if trip_data:
                # Find or create the trip
                trip, created = Trip.objects.get_or_create(
                    user=request.user,
                    origin=trip_data['origin'],
                    destination=trip_data['destination'],
                    start_date=trip_data['start_date'],
                    end_date=trip_data['end_date'],
                    defaults={'travelers': trip_data.get('travelers', 1)}
                )
                
                # Save the hotel
                SavedHotel.objects.create(
                    trip=trip,
                    name=hotel_name,
                    address=hotel_address,
                    price=hotel_price,
                    rating=hotel_rating
                )
                
                return JsonResponse({
                    'status': 'success', 
                    'message': f'{hotel_name} saved to your trip!'
                })
            
            return JsonResponse({
                'status': 'error', 
                'message': 'No active trip found. Please plan a trip first.'
            })
            
        except Exception as e:
            return JsonResponse({
                'status': 'error', 
                'message': f'Failed to save hotel: {str(e)}'
            })
    
    return JsonResponse({
        'status': 'error', 
        'message': 'Invalid request method.'
    })