import httpx


async def get_weather(latitude: float, longitude: float) -> dict:
    """Fetch weather forecast from Open-Meteo (free, no API key needed)."""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "precipitation",
            "weather_code",
            "wind_speed_10m"
        ],
        "daily": [
            "precipitation_sum",
            "temperature_2m_max",
            "temperature_2m_min"
        ],
        "timezone": "Asia/Kolkata",
        "forecast_days": 3
    }

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.get(url, params=params)
        response.raise_for_status()
        data = response.json()

    current = data.get("current", {})
    daily = data.get("daily", {})

    return {
        "temperature": current.get("temperature_2m"),
        "humidity": current.get("relative_humidity_2m"),
        "rainfall": current.get("precipitation"),
        "wind_speed": current.get("wind_speed_10m"),
        "weather_code": current.get("weather_code"),
        "forecast_3day": {
            "dates": daily.get("time", []),
            "max_temp": daily.get("temperature_2m_max", []),
            "min_temp": daily.get("temperature_2m_min", []),
            "rainfall": daily.get("precipitation_sum", [])
        }
    }


def get_weather_advice(weather: dict) -> str:
    """Generate simple weather-based farming advice."""
    temp = weather.get("temperature", 25)
    humidity = weather.get("humidity", 50)
    rainfall = weather.get("rainfall", 0)

    advice_parts = []

    if rainfall and rainfall > 5:
        advice_parts.append("बारिश हो रही है - खेत में जलभराव से बचें और स्प्रे न करें।")
    elif rainfall and rainfall > 0:
        advice_parts.append("हल्की बारिश की संभावना - आज छिड़काव टालें।")
    else:
        advice_parts.append("मौसम साफ है - छिड़काव के लिए उचित समय है।")

    if temp and temp > 38:
        advice_parts.append("तापमान बहुत अधिक है - सुबह या शाम को छिड़काव करें।")
    elif temp and temp < 15:
        advice_parts.append("तापमान कम है - फसल को ठंड से बचाएं।")

    if humidity and humidity > 80:
        advice_parts.append("नमी अधिक है - फंगल रोग का खतरा बढ़ सकता है।")

    return " ".join(advice_parts) if advice_parts else "मौसम सामान्य है।"
