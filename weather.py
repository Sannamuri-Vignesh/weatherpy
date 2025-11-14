import requests
from config import API_KEY

def get_weather(city):
    """Fetch weather data from OpenWeatherMap"""

    base_url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        res = requests.get(base_url, params=params)
        data = res.json()

        if data.get("cod") != 200:
            return {"error": data.get("message", "City not found")}

        return {
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "weather": data["weather"][0]["description"].title()
        }

    except Exception as e:
        return {"error": str(e)}
