from django.urls import path
from . import views

urlpatterns = [
    path('', views.explore_city, name='explore_city'),
]