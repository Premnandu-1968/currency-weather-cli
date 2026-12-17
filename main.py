import requests
from api import convert_currency, get_weather

amount = 50
try:
    result = convert_currency(amount, "USD", "INR")
    print(f"{amount} USD = {result} INR")
except requests.exceptions.RequestException:
    print("Network problem. Check your internet and try again for currency conversion")

city = "Hyderabad"
try:
    data = get_weather(city)
    if data is None:
        print("City not found. Try a city name like Hyderabad.")
    else:
        temp = data['temp']
        wind = data['wind']
        print(f"The temperature in {data['city']} is {temp} degrees centigrade and wind is flowing with a speed of {wind}km/h")
except requests.exceptions.RequestException:
    print("Network problem. Check your internet and try again and try getting weather data")
