from weather import get_weather

print("=== WeatherPy - Weather Info CLI ===\n")

while True:
    city = input("Enter city name (or 'exit' to quit): ")

    if city.lower() == "exit":
        print("Goodbye!")
        break

    result = get_weather(city)

    if "error" in result:
        print("Error:", result["error"])
    else:
        print(f"\nWeather in {city.title()}:")
        print(f"Temperature: {result['temperature']}°C")
        print(f"Humidity: {result['humidity']}%")
        print(f"Condition: {result['weather']}\n")
