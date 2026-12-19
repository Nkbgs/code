
import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("WEATHER_API_KEY")

if not api_key:
    raise ValueError("API key not found. Make sure WEATHER_API_KEY is set in your .env file.")

def get_weather(city):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url, timeout=5)

    return response


def display_weather(data):

    city_name = data['name']
    temp = data['main']['temp']
    humidity = data['main']['humidity']
    feels_like = data['main']['feels_like']
    wind_speed = data['wind']['speed']
    weather_condition = data['weather'][0]['description']

    print()
    print("=" * 35)
    print(f"{'Weather Report':^35}")
    print("=" * 35)

    print(f"{'City':<12}: {city_name}")
    print()

    print(f"{'Temperature':<12}: {temp}°C")
    print(f"{'Feels Like':<12}: {feels_like}°C")
    print()

    print(f"{'Humidity':<12}: {humidity}%")
    print(f"{'Condition':<12}: {weather_condition}")
    print()

    print(f"{'Wind Speed':<12}: {wind_speed} m/s")

    print("=" * 35)


def ask_to_continue():

    while True:
        choice = input("Search again? (y/n): ").strip().lower()

        if choice == "y":
            return True

        elif choice == "n":
            return False

        else:
            print("Invalid input. Please enter 'y' or 'n'.")


def main():

    while True:

        user_city = input("Enter your city: ")

        try:
            weather_response = get_weather(user_city)

        except requests.exceptions.ConnectionError:
            print("No internet connection.")

        except requests.exceptions.Timeout:
            print("The server took too long to respond.")

        except Exception:
            print("Something unexpected happened.")

        else:
            if weather_response.status_code == 200:
                city_data = weather_response.json()
                display_weather(city_data)

            else:
                print("City not found.")

        if not ask_to_continue():
            print()
            print("-" * 35)
            print("Thank you for using my app!")
            print("-" * 35)
            return


main()
