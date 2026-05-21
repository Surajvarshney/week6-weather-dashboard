def display_weather(weather):
    
    if weather is None:
        print("Weather data not found")
        return

    print("\n------ Weather Report ------")
    print(f"City: {weather['city']}")
    print(f"Temperature: {weather['temperature']} °C")
    print(f"Humidity: {weather['humidity']}%")
    print(f"Wind Speed: {weather['wind_speed']} m/s")
    print(f"Condition: {weather['condition']}")