from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from my_smart_trip.session_manager import TripSessionManager
from trip_planner.models import City
from trip_planner.utils import get_real_attractions  # Updated import

@login_required
def explore_city(request):
    trip_data = TripSessionManager.get_trip_data(request)
    
    if not trip_data:
        return redirect('plan_trip')
    
    destination = trip_data['destination']
    
    # Get REAL attractions data only
    real_attractions = get_real_attractions(destination)
    
    # Get city information
    try:
        city = City.objects.get(name__icontains=destination)
        city_info = {
            'name': city.name,
            'description': city.description,
            'best_time_to_visit': city.best_time_to_visit,
            'language': 'Hindi, English',
            'currency': 'Indian Rupee (₹)'
        }
    except City.DoesNotExist:
        city_info = {
            'name': destination,
            'description': f"Explore the beautiful city of {destination}.",
            'best_time_to_visit': 'October to March',
            'language': 'Hindi, English',
            'currency': 'Indian Rupee (₹)'
        }
    
    context = {
        'trip_data': trip_data,
        'city': city_info,
        'attractions': real_attractions,
        'is_real_data': len(real_attractions) > 0
    }
    
    return render(request, 'city_explorer/explore.html', context)