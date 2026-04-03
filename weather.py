import requests
from colorama import Fore, Style, init

# Initialize colorama for colored terminal output
init(autoreset=True)

def get_weather(city: str, api_key: str) -> None:
    """
    Fetch and display live weather for a given city.
    
    Args:
        city: Name of the city
        api_key: Your OpenWeatherMap API key
    """
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        # Check if city was found
        if data["cod"] != 200:
            print(Fore.RED + f"\n❌ City '{city}' not found. Please check the spelling.\n")
            return

        # Extract weather details
        city_name    = data["name"]
        country      = data["sys"]["country"]
        temp         = data["main"]["temp"]
        condition    = data["weather"][0]["description"].capitalize()
        wind         = data["wind"]["speed"]
        humidity     = data["main"]["humidity"]

        # Display results
        print(Fore.CYAN + f"\n🌤️  Weather in {city_name}, {country}")
        print(Fore.CYAN + "─" * 30)
        print(Fore.YELLOW + f"🌡️  Temperature  : {temp}°C")
        print(Fore.BLUE   + f"🌤️  Condition    : {condition}")
        print(Fore.GREEN  + f"💨  Wind Speed   : {wind} km/h")
        print(Fore.CYAN   + f"💧  Humidity     : {humidity}%")
        print(Fore.CYAN + "─" * 30 + "\n")

    except Exception as e:
        print(Fore.RED + f"\n❌ Something went wrong: {e}\n")


def main():
    """Main function - runs the weather app loop."""
    print(Fore.CYAN + "\n⛅ Welcome to Weather-CLI!")

    # Paste your API key here
    API_KEY = "a287ab8f97dd94805ad529df756fb8c5"

    while True:
        city = input(Fore.WHITE + "\nEnter city name (or 'quit' to exit): ").strip()

        if city.lower() == "quit":
            print(Fore.CYAN + "\n👋 Goodbye!\n")
            break

        if city:
            get_weather(city, API_KEY)


if __name__ == "__main__":
    main()