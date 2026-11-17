import requests
from django.conf import settings


def get_weather(lat, lon):
    """Fetch current weather from OpenWeatherMap. Returns dict or None."""
    if not settings.WEATHER_API_KEY or not lat or not lon:
        return None

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "lat": float(lat),
        "lon": float(lon),
        "appid": settings.WEATHER_API_KEY,
        "units": "metric",
    }
    try:
        r = requests.get(url, params=params, timeout=5)
        r.raise_for_status()
        data = r.json()
        return {
            "temp": round(data["main"]["temp"], 1),
            "feels_like": round(data["main"]["feels_like"], 1),
            "description": data["weather"][0]["description"].title(),
            "icon": data["weather"][0]["icon"],
            "humidity": data["main"]["humidity"],
            "wind": data["wind"]["speed"],
        }
    except Exception:
        return None