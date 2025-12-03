from django.contrib import admin
from .models import City, Trip, SavedHotel, SavedRestaurant

@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'best_time_to_visit', 'attractions_count')
    list_filter = ('country', 'best_time_to_visit')
    search_fields = ('name', 'country', 'description', 'popular_attractions')
    ordering = ('name',)
    list_per_page = 20
    
    # Custom field to show attractions count
    def attractions_count(self, obj):
        return len(obj.get_attractions_list())
    attractions_count.short_description = 'Attractions Count'
    
    # Fields to display in detail view
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'country', 'description')
        }),
        ('Travel Information', {
            'fields': ('best_time_to_visit', 'popular_attractions')
        }),
        ('Media', {
            'fields': ('image',),
            'classes': ('collapse',)
        }),
        ('Location', {
            'fields': ('latitude', 'longitude'),
            'classes': ('collapse',)
        })
    )

@admin.register(SavedHotel)
class SavedHotelAdmin(admin.ModelAdmin):
    list_display = ('name', 'trip', 'price', 'rating', 'get_destination', 'get_user')
    list_filter = ('rating', 'trip__destination')
    search_fields = ('name', 'address', 'trip__destination')
    list_editable = ('price', 'rating')
    list_per_page = 20
    
    # Custom methods to show related trip info
    def get_destination(self, obj):
        return obj.trip.destination
    get_destination.short_description = 'Destination'
    
    def get_user(self, obj):
        return obj.trip.user.username
    get_user.short_description = 'User'
    
    # Fields to display in detail view
    fieldsets = (
        ('Hotel Information', {
            'fields': ('name', 'address', 'price', 'rating')
        }),
        ('Trip Information', {
            'fields': ('trip',)
        })
    )

@admin.register(SavedRestaurant)
class SavedRestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'cuisine', 'trip', 'price_range', 'rating', 'get_destination')
    list_filter = ('cuisine', 'price_range', 'rating')
    search_fields = ('name', 'cuisine', 'address')
    list_editable = ('price_range', 'rating')
    list_per_page = 20
    
    def get_destination(self, obj):
        return obj.trip.destination
    get_destination.short_description = 'Destination'

@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ('user', 'origin', 'destination', 'start_date', 'end_date', 'travelers', 'created_at', 'duration_days')
    list_filter = ('start_date', 'destination', 'created_at')
    search_fields = ('origin', 'destination', 'user__username')
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)
    list_per_page = 20
    
    # Custom field to calculate trip duration
    def duration_days(self, obj):
        if obj.start_date and obj.end_date:
            return (obj.end_date - obj.start_date).days
        return 0
    duration_days.short_description = 'Duration (days)'