from django.shortcuts import render

# Create your views here.
import requests
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.contrib import messages
from .models import Trip, City, SavedHotel, SavedRestaurant
from my_smart_trip.session_manager import TripSessionManager
from .utils import get_weather_data, get_city_news, calculate_distance
from django.utils import timezone
from datetime import date
from django.contrib import messages

def home(request):
    # Get featured Indian cities
    indian_cities = City.objects.filter(country='India')[:8]
    
    # Get other international cities
    other_cities = City.objects.exclude(country='India')[:4]
    
    context = {
        'indian_cities': indian_cities,
        'other_cities': other_cities,
        'featured_cities': list(indian_cities) + list(other_cities)
    }
    return render(request, 'trip_planner/home.html', context)


@login_required
def plan_trip(request):
    if request.method == 'POST':
        origin = request.POST.get('origin')
        destination = request.POST.get('destination')
        start_date_str = request.POST.get('start_date')
        end_date_str = request.POST.get('end_date')
        travelers = request.POST.get('travelers', 1)
        
        # Initialize errors list
        errors = []
        
        # Validate required fields
        if not all([origin, destination, start_date_str, end_date_str]):
            errors.append("All fields are required.")
        
        # Validate dates
        try:
            start_date = date.fromisoformat(start_date_str)
            end_date = date.fromisoformat(end_date_str)
            
            today = timezone.now().date()
            #
            # Check if start date is today or in future
            if start_date < today:
                errors.append("Start date cannot be in the past. Please select today or a future date.")
            
            # Check if end date is after start date
            if end_date <= start_date:
                errors.append("End date must be after start date.")
                
        except (ValueError, TypeError):
            errors.append("Please enter valid dates.")
        
        # Validate travelers
        try:
            travelers_int = int(travelers)
            if travelers_int < 1 or travelers_int > 10:
                errors.append("Number of travelers must be between 1 and 10.")
        except (ValueError, TypeError):
            errors.append("Please enter a valid number of travelers.")
        
        # If there are errors, show them and re-render form
        if errors:
            for error in errors:
                messages.error(request, error)
            return render(request, 'trip_planner/plan_trip.html')
        
        # If validation passes, proceed
        trip_data = {
            'origin': origin,
            'destination': destination,
            'start_date': start_date_str,
            'end_date': end_date_str,
            'travelers': travelers_int
        }
        
        # Save to session
        TripSessionManager.set_trip_data(request, trip_data)
        
        # Save to database
        trip = Trip.objects.create(
            user=request.user,
            origin=origin,
            destination=destination,
            start_date=start_date,
            end_date=end_date,
            travelers=travelers_int
        )
        
        messages.success(request, 'Trip planned successfully!')
        return redirect('trip_overview')
    
    # GET request - set today's date as default min in template
    
    context = {
        'today': timezone.now().date().isoformat()
    }
    return render(request, 'trip_planner/plan_trip.html', context)
@login_required
def trip_overview(request):
    trip_data = TripSessionManager.get_trip_data(request)
    
    if not trip_data:
        messages.warning(request, 'Please plan a trip first.')
        return redirect('plan_trip')
    
    # Get various data
    weather_data = get_weather_data(trip_data['destination'])
    news_data = get_city_news(trip_data['destination'])
    distance_data = calculate_distance(trip_data['origin'], trip_data['destination'])
    
    context = {
        'trip_data': trip_data,
        'weather': weather_data,
        'news': news_data,
        'distance': distance_data
    }
    
    return render(request, 'trip_planner/trip_overview.html', context)

@login_required
def my_trips(request):
    trips = Trip.objects.filter(user=request.user)
    return render(request, 'trip_planner/my_trips.html', {'trips': trips})

@login_required
def delete_trip(request, trip_id):
    trip = get_object_or_404(Trip, id=trip_id, user=request.user)
    trip.delete()
    messages.success(request, 'Trip deleted successfully.')
    return redirect('my_trips')

# API endpoints for AJAX calls
def weather_api(request, city):
    data = get_weather_data(city)
    return JsonResponse(data)

def news_api(request, city):
    data = get_city_news(city)
    return JsonResponse({'articles': data})

@login_required
def trip_details(request, trip_id):
    trip = get_object_or_404(Trip, id=trip_id, user=request.user)
    
    # Set this trip data in session for use in other modules
    # set thi trip data in session foruse in other modules
    #set this trip data in sesion forin oher module
    trip_data = {
        'origin': trip.origin,
        'destination': trip.destination,
        'start_date': trip.start_date.isoformat(),
        'end_date': trip.end_date.isoformat(),
        'travelers': trip.travelers
    }
    
    TripSessionManager.set_trip_data(request, trip_data)
    
    # Get additional data for this trip
    weather_data = get_weather_data(trip.destination)
    news_data = get_city_news(trip.destination)
    distance_data = calculate_distance(trip.origin, trip.destination)
    
    # Get saved hotels and restaurants for this trip
    saved_hotels = SavedHotel.objects.filter(trip=trip)
    saved_restaurants = SavedRestaurant.objects.filter(trip=trip)
    
    context = {
        'trip': trip,
        'weather': weather_data,
        'news': news_data,
        'distance': distance_data,
        'saved_hotels': saved_hotels,
        'saved_restaurants': saved_restaurants,
    }
    
    return render(request, 'trip_planner/trip_details.html', context)

def test_apis(request):
    """Test API endpoints to see what's working"""
    from .utils import get_real_hotels, get_real_restaurants, get_real_attractions
    
    test_city = 'Delhi'
    
    hotels = get_real_hotels(test_city)
    restaurants = get_real_restaurants(test_city)
    attractions = get_real_attractions(test_city)
    
    context = {
        'hotels_count': len(hotels),
        'restaurants_count': len(restaurants),
        'attractions_count': len(attractions),
        'hotels': hotels[:3],
        'restaurants': restaurants[:3],
        'attractions': attractions[:3],
    }
    
    return render(request, 'trip_planner/test_apis.html', context)


