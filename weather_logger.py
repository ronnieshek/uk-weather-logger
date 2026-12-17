import os
import csv
import requests


def feel(temp):
    if temp < 5:
        return "COLD"
    elif temp <= 15:
        return "MILD"
    else:
        return "WARM"


url = "https://api.open-meteo.com/v1/forecast"

cities = [
    {"name": "London", "lat": 51.5072, "lon": -0.1276},
    {"name": "Manchester", "lat": 53.4808, "lon": -2.2426},
    {"name": "Edinburgh", "lat": 55.9533, "lon": -3.1883},
]

saved_count = 0

for city in cities:
    params = {
        "latitude": city["lat"],
        "longitude": city["lon"],
        "current": "temperature_2m,wind_speed_10m"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException:
        print(f"Could not get weather for {city['name']}")
        continue

    else:
        time = data["current"]["time"]
        temp = data["current"]["temperature_2m"]
        wind = data["current"]["wind_speed_10m"]
        status = feel(temp)

        print(f"{city['name']}: {temp}C, wind {wind} km/h, {status}")

        file_exists = os.path.exists("cities_log.csv")

        with open("cities_log.csv", "a", newline="") as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(
                    ["city", "time", "temperature_c", "wind_kmh", "feels"])
            writer.writerow([city["name"], time, temp, wind, status])

        saved_count = saved_count + 1

print(f"Saved {saved_count} of {len(cities)} cities")
