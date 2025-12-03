class TripSessionManager:
    @staticmethod
    def set_trip_data(request, trip_data):
        """Store trip data in session"""
        request.session['trip_data'] = {
            'origin': trip_data.get('origin'),
            'destination': trip_data.get('destination'),
            'start_date': trip_data.get('start_date'),
            'end_date': trip_data.get('end_date'),
            'travelers': trip_data.get('travelers', 1)
        }
        request.session.modified = True
    
    @staticmethod
    def get_trip_data(request):
        """Retrieve trip data from session"""
        return request.session.get('trip_data', {})
    
    @staticmethod
    def clear_trip_data(request):
        """Clear trip data from session"""
        if 'trip_data' in request.session:
            del request.session['trip_data']