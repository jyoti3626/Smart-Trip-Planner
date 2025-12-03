from django.urls import path
from . import views

urlpatterns = [
    path('', views.find_transport, name='find_transport'),
]