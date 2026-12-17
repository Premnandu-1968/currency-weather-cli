import requests

def convert_currency(amount, from_cur, to_cur):
    url = "https://api.frankfurter.dev/v1/latest"
    params = {"base": from_cur, "symbols": to_cur}
    response = requests.get(url, params = params, timeout=10)
    response.raise_for_status()

    data = response.json()
    return data["rates"][to_cur]*amount

def get_weather(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": city, "count":1}
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()
    results = data.get("results")
    if not results:
        return None
    place = results[0]
    lat, lon = place["latitude"], place["longitude"]

    weather_url = "https://api.open-meteo.com/v1/forecast"
    params2 = {"latitude": lat, "longitude": lon, "current_weather": "true"}
    response2 = requests.get(weather_url, params=params2, timeout=10)
    response2.raise_for_status()

    weather_data = response2.json()
    current = weather_data["current_weather"]
    return {"city": city, "temp": current["temperature"], "wind": current["windspeed"]}

