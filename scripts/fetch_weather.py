import requests
import json
import os

os.makedirs("raw_data/weather", exist_ok=True)
print("Hitting Open-Meteo API for historical wind data...")

# Fetching January 2024 daily max wind speeds for JFK Airport
url = "https://archive-api.open-meteo.com/v1/archive?latitude=40.64&longitude=-73.78&start_date=2024-01-01&end_date=2024-01-31&daily=wind_speed_10m_max&timezone=America%2FNew_York"

response = requests.get(url)

if response.status_code == 200:
    file_path = "raw_data/weather/jfk_wind_jan2024.json"
    with open(file_path, "w") as f:
        json.dump(response.json(), f, indent=4)
    print(f"Success! Weather data saved to {file_path}")
else:
    print(f"Error connecting to API. Status code: {response.status_code}")
