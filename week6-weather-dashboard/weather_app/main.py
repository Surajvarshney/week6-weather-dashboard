from weather_app.weather_api import get_weather
from weather_app.weather_parser import parse_weather
from weather_app.weather_display import display_weather

city = input("Enter city name: ")

data = get_weather(city)

weather = parse_weather(data)

display_weather(weather)