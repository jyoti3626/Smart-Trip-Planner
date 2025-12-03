// Auto-complete for cities
function initAutocomplete() {
    const originInput = document.getElementById('origin');
    const destinationInput = document.getElementById('destination');
    
    if (originInput && destinationInput) {
        // Initialize Google Places Autocomplete
        const autocomplete1 = new google.maps.places.Autocomplete(originInput);
        const autocomplete2 = new google.maps.places.Autocomplete(destinationInput);
    }
}

// Date validation
function validateDates() {
    const startDate = new Date(document.getElementById('start_date').value);
    const endDate = new Date(document.getElementById('end_date').value);
    
    if (startDate && endDate && startDate > endDate) {
        alert('End date must be after start date');
        return false;
    }
    return true;
}

// Load weather data dynamically
async function loadWeatherData(city) {
    try {
        const response = await fetch(`/api/weather/${city}/`);
        const data = await response.json();
        updateWeatherDisplay(data);
    } catch (error) {
        console.error('Error loading weather data:', error);
    }
}

function updateWeatherDisplay(weatherData) {
    const weatherElement = document.getElementById('weather-display');
    if (weatherElement && weatherData) {
        weatherElement.innerHTML = `
            <div class="weather-card">
                <h5>Weather in ${weatherData.city}</h5>
                <p>Temperature: ${weatherData.temperature}°C</p>
                <p>Condition: ${weatherData.condition}</p>
            </div>
        `;
    }
}

// Initialize when document is ready
document.addEventListener('DOMContentLoaded', function() {
    // Initialize autocomplete if on plan trip page
    if (document.getElementById('origin')) {
        initAutocomplete();
    }
    
    // Add date validation to form
    const tripForm = document.querySelector('form');
    if (tripForm) {
        tripForm.addEventListener('submit', function(e) {
            if (!validateDates()) {
                e.preventDefault();
            }
        });
    }
});