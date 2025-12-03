from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from my_smart_trip.session_manager import TripSessionManager

@login_required
def find_transport(request):
    trip_data = TripSessionManager.get_trip_data(request)
    
    if not trip_data:
        return redirect('plan_trip')
    
    # Mock transport data for Indian routes
    flights = [
        {
            'airline': 'IndiGo',
            'flight_no': '6E-123',
            'departure': '08:00 AM',
            'arrival': '10:30 AM',
            'duration': '2h 30m',
            'price': 4500,
            'stops': 'Non-stop',
            'from_city': trip_data['origin'],
            'to_city': trip_data['destination']
        },
        {
            'airline': 'Air India',
            'flight_no': 'AI-456',
            'departure': '02:15 PM',
            'arrival': '05:45 PM',
            'duration': '3h 30m',
            'price': 3800,
            'stops': '1 stop',
            'from_city': trip_data['origin'],
            'to_city': trip_data['destination']
        }
    ]
    
    trains = [
        {
            'train_name': 'Rajdhani Express',
            'train_no': '12951',
            'departure': '09:30 AM',
            'arrival': '02:45 PM',
            'duration': '5h 15m',
            'price': 1500,
            'class': 'AC First',
            'from_city': trip_data['origin'],
            'to_city': trip_data['destination']
        },
        {
            'train_name': 'Shatabdi Express',
            'train_no': '12001',
            'departure': '06:00 AM',
            'arrival': '11:30 AM',
            'duration': '5h 30m',
            'price': 1200,
            'class': 'AC Chair Car',
            'from_city': trip_data['origin'],
            'to_city': trip_data['destination']
        }
    ]
    
    buses = [
        {
            'bus_company': 'Volvo AC',
            'bus_no': 'V-321',
            'departure': '07:00 PM',
            'arrival': '06:30 AM',
            'duration': '11h 30m',
            'price': 1200,
            'type': 'Sleeper',
            'from_city': trip_data['origin'],
            'to_city': trip_data['destination']
        },
        {
            'bus_company': 'Ordinary Bus',
            'bus_no': 'OB-123',
            'departure': '08:00 PM',
            'arrival': '08:00 AM',
            'duration': '12h 00m',
            'price': 600,
            'type': 'Semi-Sleeper',
            'from_city': trip_data['origin'],
            'to_city': trip_data['destination']
        }
    ]
    
    context = {
        'trip_data': trip_data,
        'flights': flights,
        'trains': trains,
        'buses': buses
    }
    
    return render(request, 'transport/transport.html', context)