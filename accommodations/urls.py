from django.urls import path
from . import views

urlpatterns = [
    path('hotels/', views.find_hotels, name='find_hotels'),
    path('restaurants/', views.find_restaurants, name='find_restaurants'),
    path('save-hotel/', views.save_hotel, name='save_hotel'),
]