import requests
from api import convert_currency, get_weather
from storage import save_entry, load_history


def weather_option():
    city = input("Enter city name: ").strip()
    try:
        data = get_weather(city)  # call get_weather
        if data is None:
            print("City not found. Try a city name like Hyderabad.")
        else:
            temp = data['temp']
            wind = data['wind']
            message = f"The temperature in {data['city']} is {temp} degrees centigrade and wind is flowing with a speed of {wind} km/h"
            print(message)
            save_entry("weather", message)
    except requests.exceptions.RequestException:
        print("Network problem. Check your internet and try again.")


def currency_option():
    # 1. ask for amount, from currency, to currency with input()
    try:
        amount = float(input("Enter an amount to be converted: "))
    except ValueError:
        print("Amount must be a number.")
        return
    # Guard clause 1
    if amount<=0:
        print("Amount must be positive.")
        return

    from_cur = input("From currency (example: USD, INR, GBP): ").strip().upper()
    to_cur = input("To currency (example: USD, INR, GBP): ").strip().upper()

    # Guard clause 2
    if not from_cur or not to_cur:
        print("Enter correct From currency" if not from_cur else "Enter correct To currency")
        return

    # Guard Clause 3
    if from_cur == to_cur:
        print("Same currency conversion results same amount")
        conversion_message = f"{amount} {from_cur} = {amount} {to_cur}"
        print(conversion_message)
        save_entry("currency", conversion_message)
        return

    # 2. calling convert_currency inside try/except
    try:
        result = convert_currency(amount, from_cur, to_cur)
        conversion_message = f"{amount} {from_cur} = {result:.2f} {to_cur}"
        print(conversion_message)
        save_entry("currency", conversion_message)
    except requests.exceptions.RequestException:
        print("Could not convert. Check your internet and the currency codes.")

def history_option():
    history = load_history()
    if not history:
        print("No history yet.")
        return
    for number, entry in enumerate(history, start=1):
        print(f"{number}. [{entry['time']}] {entry['text']}")


# Main Function ----------------X----------------        
def main():
    while True:
        print("\n--- Weather & Currency Tool ---")
        print("1. Weather")
        print("2. Convert currency")
        print("3. History")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            weather_option()
        elif choice == "2":
            currency_option()
        elif choice == "3":
            history_option()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()