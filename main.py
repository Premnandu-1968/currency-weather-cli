from api import convert_currency, get_weather

amount = 50
result = convert_currency(amount, "USD", "INR")
print(f"{amount} USD = {result} INR")

data = get_weather("Hyderabad")
sentence = f"The temperature in {data["city"]} is {data["temp"]} degrees centigrade and wind is flowing with a speed of {data["wind"]}km/h"
print(sentence)