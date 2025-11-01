from django.shortcuts import render, redirect
from .models import City_table
import requests

def members(request):
    # Your OpenWeatherMap API key
    api_key = "e4939804934f924b697d12207e724f4d"
    url = "https://api.openweathermap.org/data/2.5/weather?q={}&units=metric&appid={}"

    if request.method == "POST":
        # --- Remove city if requested ---
        if 'remove_city' in request.POST:
            city_name = request.POST.get('remove_city')
            City_table.objects.filter(name=city_name).delete()
            return redirect('members')  # redirect to this view again

        # --- Add new city ---
        city_name = request.POST.get('city')
        if city_name:
            city_name = city_name.strip().title()
            # Avoid duplicates
            if not City_table.objects.filter(name=city_name).exists():
                City_table.objects.create(name=city_name)
        return redirect('members')

    # --- Fetch weather for all cities ---
    cities = City_table.objects.all()
    weather_list = []

    for city in cities:
        try:
            response = requests.get(url.format(city.name, api_key)).json()
            if response.get('cod') == 200:
                weather_data = {
                    'city': city.name,
                    'temperature': round(response['main']['temp'], 1),
                    'description': response['weather'][0]['description'].title(),
                }
                weather_list.append(weather_data)
            else:
                # Automatically remove invalid city names
                city.delete()
        except Exception as e:
            print(f"Error fetching weather for {city.name}: {e}")

    context = {'weather_list': weather_list}
    return render(request, 'index.html', context)
