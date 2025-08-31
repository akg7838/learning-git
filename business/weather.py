from dotenv import load_dotenv
import os
import requests
from pprint import pprint

load_dotenv()

def get_weather(city):
    api_key = os.getenv("API_Key")
    print(f"Using API Key: {api_key}")  # Debugging line to check if the API key is loaded correctly
    if not api_key:
        print("API Key not found. Please set the API_Key environment variable.")
        return None
    base_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
    response = requests.get(base_url)
    if response:
        return response.json()
    return None 
if __name__ == "__main__":
    print("Weather App")
    city = input("Enter your city: ")
    weather_data = get_weather(city)
    pprint(weather_data)
    if weather_data:
        main = weather_data.get("main", {})
        weather = weather_data.get("weather", [{}])[0]
        print(f"Temperature: {main.get('temp')}°F")
        print(f"Weather: {weather.get('description')}")
    else:
        print("Could not retrieve weather data.")