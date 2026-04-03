# 🌤️ Weather-CLI

A Python command-line app that fetches live weather 
data for any city in the world using the OpenWeatherMap API.

## 🚀 Features
- Live weather data for any city
- Shows temperature, condition, wind speed and humidity
- Colorful terminal output
- Error handling for invalid city names

## 🛠️ Technologies Used
- Python 3.12
- requests
- colorama
- OpenWeatherMap API

## ⚙️ Setup & Run

1. Clone the repository:
   git clone https://github.com/yourusername/weather-cli.git

2. Install dependencies:
   py -m pip install requests colorama

3. Add your API key in weather.py:
   API_KEY = "your_api_key_here"

4. Run the app:
   py weather.py

## 📸 Example Output

⛅ Welcome to Weather-CLI!

Enter city name (or 'quit' to exit): London

🌤️  Weather in London, UK
──────────────────────────
🌡️  Temperature  : 18°C
🌤️  Condition    : Partly Cloudy
💨  Wind Speed   : 14 km/h
💧  Humidity     : 72%
──────────────────────────