# mcpserver/tools.py

def get_weather(city: str) -> str:
    """Return fake weather data for demonstration."""
    data = {
        "London": "Rainy and 12°C",
        "New York": "Sunny and 18°C",
        "Tokyo": "Cloudy and 15°C"
    }
    return data.get(city, "Weather data unavailable")
