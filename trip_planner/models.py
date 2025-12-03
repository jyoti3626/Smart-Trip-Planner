from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class City(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='cities/', blank=True, null=True)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    popular_attractions = models.TextField(blank=True)  # Store as comma-separated
    best_time_to_visit = models.CharField(max_length=100, blank=True)
    
    class Meta:
        verbose_name_plural = "Cities"
    
    def __str__(self):
        return f"{self.name}, {self.country}"
    
    def get_attractions_list(self):
        if self.popular_attractions:
            return [attr.strip() for attr in self.popular_attractions.split(',')]
        return []

class Trip(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    origin = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    travelers = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.origin} to {self.destination} - {self.user.username}"

class SavedHotel(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    address = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    rating = models.FloatField()
    
    def __str__(self):
        return self.name

class SavedRestaurant(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    cuisine = models.CharField(max_length=100)
    address = models.TextField()
    price_range = models.CharField(max_length=10)
    rating = models.FloatField()
    
    def __str__(self):
        return self.name