import requests
from api import convert_currency, get_weather


def weather_option():
    city = input("Enter city name: ").strip()
    try:
        data = get_weather(city)  # call get_weather
        if data is None:
            print("City not found. Try a city name like Hyderabad.")
        else:
            temp = data['temp']
            wind = data['wind']
            print(f"The temperature in {data['city']} is {temp} degrees centigrade and wind is flowing with a speed of {wind} km/h")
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
        print(f"{amount} {from_cur} = {amount} {to_cur}")
        return

    # 2. calling convert_currency inside try/except
    try:
        result = convert_currency(amount, from_cur, to_cur)
        print(f"{amount} {from_cur} = {result:.2f} {to_cur}")
    except requests.exceptions.RequestException:
        print("Could not convert. Check your internet and the currency codes.")


def main():
    while True:
        print("\n--- Weather & Currency Tool ---")
        print("1. Weather")
        print("2. Convert currency")
        print("3. History (coming soon)")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            weather_option()
        elif choice == "2":
            currency_option()
        elif choice == "3":
            print("History is coming soon.")
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()