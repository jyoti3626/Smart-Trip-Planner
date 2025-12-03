from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('plan-trip/', views.plan_trip, name='plan_trip'),
    path('trip-overview/', views.trip_overview, name='trip_overview'),
    path('my-trips/', views.my_trips, name='my_trips'),
    path('trip-details/<int:trip_id>/', views.trip_details, name='trip_details'),  # Add this line
    path('delete-trip/<int:trip_id>/', views.delete_trip, name='delete_trip'),
    path('api/weather/<str:city>/', views.weather_api, name='weather_api'),
    path('api/news/<str:city>/', views.news_api, name='news_api'),
    path('test-apis/', views.test_apis, name='test_apis'),
]